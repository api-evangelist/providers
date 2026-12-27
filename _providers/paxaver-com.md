---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/paxaver-com/authentication/paxaver-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paxaver-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paxaver-com/well-known/paxaver-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/paxaver-com-security.txt
- group: agent
  href: https://artifacts.apis.io/paxaver-com/well-known/paxaver-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paxaver-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/paxaver-com/hosts/paxaver-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paxaver-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/paxaver-com/vendors/paxaver-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paxaver-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paxaver.com/en/ny/privacy/terms
- group: operate
  title: ''
  type: Support
  url: https://paxaver.com/en/ny/help
- group: auth
  title: ''
  type: Security
  url: https://paxaver.com/en/ny/privacy/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paxaver.com/en/ny/privacy
- group: start
  title: ''
  type: Login
  url: https://paxaver.com/en/ny/auth/login
- group: auth
  href: https://artifacts.apis.io/paxaver-com/security/paxaver-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paxaver-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paxaver-com/security/paxaver-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paxaver-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paxaver.com/
coverage:
  checked: '2026-11-20'
  detail: The provider's website hosts only HTML documentation without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://paxaver.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Paxaver provides an AI‑first platform that streamlines school lunch ordering, event planning, fundraising, and volunteer coordination for families, parents, and school communities. By integrating menu selection, allergy management, calendar events, and payment processing into a single interface, Paxaver helps schools reduce administrative overhead and improve communication. The service offers a free tier for families and a paid subscription for schools, with transparent pricing and no markup on card processing. Paxaver emphasizes responsible AI use, data privacy, and does not train its models on student data.
image: https://paxaver.com/favicon-com.png
layout: provider
modified: '2026-11-20'
name: Paxaver
nav: Providers
network: true
overview: 'Paxaver is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, School Management, Food Service, and Community.


  Paxaver''s developer surface includes authentication, support, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 18.4
      score: 27.6
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Paxaver Authentication
  slug: paxaver-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Paxaver Domain Security
  slug: paxaver-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Paxaver Vulnerability Disclosure
  slug: paxaver-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: paxaver-com
tags:
- Education
- Artificial Intelligence
- School Management
- Food Service
- Community
website: https://paxaver.com/
---
