---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/parity-technologies/hosts/parity-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parity-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/parity-technologies/vendors/parity-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parity-technologies-vendors.yml
- group: build
  href: https://artifacts.apis.io/parity-technologies/packages/parity-technologies-packages.yml
  title: ''
  type: SDKs
  url: packages/parity-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/parity-technologies/packages/parity-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/parity-technologies-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parity.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parity.io/privacy
- group: start
  title: ''
  type: Login
  url: https://polkadot-security.parity.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paritytech/
- group: company
  title: ''
  type: Blog
  url: https://www.parity.io/blog
- group: auth
  href: https://artifacts.apis.io/parity-technologies/security/parity-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parity-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parity.io
- group: commercial
  href: https://artifacts.apis.io/parity-technologies/terms/parity-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parity-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parity-technologies/privacy/parity-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parity-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parity-technologies/eligibility/parity-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parity-technologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/parity-technologies/data-license/parity-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parity-technologies-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paritytech/substrate-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paritytech/trinity-user-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paritytech/agent-guidance
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paritytech/polkadot-ios-community
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paritytech/polkadot-android-community
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://parity.io
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: 'Parity Technologies is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by polychain) and added to the network as a stub for full-pipeline profiling.'
image: https://www.parity.io/img/parity_og.jpg
layout: provider
modified: '2026-10-23'
name: Parity Technologies
nav: Providers
network: true
overview: 'Parity Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Parity Technologies'' developer surface includes engineering blog and 19 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.55
  coverage:
    artifact_dirs: 14
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 30.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parity-technologies/parity-technologies-2026-11-03T140939.png
security:
- kind: domain-security
  name: Parity Technologies Domain Security
  slug: parity-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: parity-technologies
tags:
- Company
website: https://parity.io
---
