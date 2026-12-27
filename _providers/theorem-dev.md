---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/theorem-dev/plans/theorem-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theorem-dev-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/theorem-dev/hosts/theorem-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theorem-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/theorem-dev/vendors/theorem-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theorem-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/theorem-dev/security/theorem-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theorem-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theorem.dev/
- group: other
  title: ''
  type: Product
  url: https://theorem.dev/product/
- group: company
  title: ''
  type: Blog
  url: https://theorem.dev/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theorem-labs
- group: operate
  title: ''
  type: Contact
  url: https://theorem.dev/talktous/
- group: company
  title: ''
  type: Careers
  url: https://theorem.dev/careers/
- group: commercial
  title: OSS Verify Terms
  type: TermsOfService
  url: https://theorem.dev/oss-verify/terms/
- group: start
  title: Verified Sandbox (break-out challenge, not an API sandbox)
  type: Demo
  url: https://sandbox.theorem.dev/
- group: other
  title: ''
  type: X
  url: https://x.com/theoremlabs
coverage:
  checked: '2026-12-24'
  detail: Theorem (theorem.dev) sells formal-verification proofs as a service and publishes no API docs, llms.txt or contract on theorem.dev or sandbox.theorem.dev, and its theorem-labs GitHub org holds only proof-assistant forks and research repos with no OpenAPI, AsyncAPI, GraphQL, .proto or WSDL files.
  evidence:
  - status: 200
    url: https://theorem.dev/
  - status: 200
    url: https://theorem.dev/product/
  - status: 200
    url: https://sandbox.theorem.dev/
  - status: 404
    url: https://theorem.dev/docs
  - status: 404
    url: https://theorem.dev/llms.txt
  - status: 200
    url: https://github.com/theorem-labs
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Theorem (Theorem Labs, PBC) is a Y Combinator-backed formal verification and AI company based at theorem.dev. It automates the writing of machine-checked proofs: customers state the properties their software must satisfy and Theorem delivers a CI-checkable proof that the code meets them across all possible executions, as an alternative to relying on tests and fuzzing. Through its OSS Verify initiative it offers free AI-driven formal verification, at the binary level, to qualifying open source projects, and it runs a public Verified Sandbox (a Linux VM inside its verified hypervisor) as a break-out challenge. Theorem does not publish a public developer API or API documentation.'
image: https://theorem.dev/logo/social-card.png
layout: provider
modified: '2026-12-24'
name: Theorem
nav: Providers
network: true
overview: 'Theorem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Formal Verification, Artificial Intelligence, Software Security, and Proof Assistants.


  Theorem''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Theorem Plans Pricing
  plan_count: 2
  slug: theorem-dev-plans-pricing
random_paper: 0
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theorem Domain Security
  slug: theorem-dev-domain-security
  summary_line: TLSv1.3
slug: theorem-dev
tags:
- Company
- Formal Verification
- Artificial Intelligence
- Software Security
- Proof Assistants
- Open Source
- Developer Tools
website: https://theorem.dev/
---
