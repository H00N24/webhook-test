methods {
	function counter() external returns uint256 envfree;
}

rule invertible {
	uint256 curr = counter();
	env e;
	inc(e);
	dec(e);
	assert counter() == curr, "dec followed by inc should give the original value";
}

rule monotone {
	uint256 curr = counter();
	env e;
	assert inc(e) > curr, "Incremented value is greater than original value";
}
