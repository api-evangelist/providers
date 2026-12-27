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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/zeneducate/security/zeneducate-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zeneducate-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/zeneducate/llms/zeneducate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeneducate-llms.txt
- group: auth
  href: https://artifacts.apis.io/zeneducate/well-known/zeneducate-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zeneducate-support-security.txt
- group: auth
  href: https://artifacts.apis.io/zeneducate/well-known/zeneducate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zeneducate-security.txt
- group: agent
  href: https://artifacts.apis.io/zeneducate/well-known/zeneducate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zeneducate-well-known.yml
- group: other
  href: https://artifacts.apis.io/zeneducate/hosts/zeneducate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zeneducate-hosts.yml
- group: other
  href: https://artifacts.apis.io/zeneducate/vendors/zeneducate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zeneducate-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.zeneducate.com/trust/hub
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zeneducate.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.zeneducate.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.zeneducate.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zeneducate.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.zeneducate.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zeneducate.com/us/lp/brand/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeneducate
- group: auth
  href: https://artifacts.apis.io/zeneducate/security/zeneducate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zeneducate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zeneducate/security/zeneducate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeneducate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zeneducate.com
coverage:
  checked: '2026-12-25'
  detail: No machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.zeneducate.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Zen Educate is a UK‑based digital staffing platform that connects qualified teachers, teaching assistants and support staff with schools across the United Kingdom. Through its web and mobile applications, the service streamlines recruitment, vetting and placement, offering schools rapid access to vetted educators while providing educators with flexible job opportunities. The company emphasizes transparency, fair pay and a B Corp certification, positioning itself as a socially responsible alternative to traditional agency staffing models.
layout: provider
modified: '2026-12-25'
name: Zen Educate
nav: Providers
network: true
overview: 'Zen Educate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Staffing, Recruiting, B Corp, and United Kingdom.


  Zen Educate''s developer surface includes support, signup flow, getting-started guide, and 15 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 18.4
      score: 26.5
      weight: 0.15
    base: 18.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zen Educate Domain Security
  slug: zeneducate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zen Educate Vulnerability Disclosure
  slug: zeneducate-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zeneducate
tags:
- Education
- Staffing
- Recruiting
- B Corp
- United Kingdom
website: https://www.zeneducate.com
---
