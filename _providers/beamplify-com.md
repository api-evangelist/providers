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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/beamplify-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/beamplify-com/hosts/beamplify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beamplify-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getamplifylife.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getamplifylife.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://beamplify.com/blog
- group: auth
  href: https://artifacts.apis.io/beamplify-com/security/beamplify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beamplify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getamplifylife.com/
coverage:
  checked: '2026-12-10'
  detail: OpenAPI spec endpoint https://api.beamplify.com/openapi.json returns 401 Unauthorized, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://api.beamplify.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-10'
description: Amplify is a comprehensive life insurance platform offering term, permanent, and cash value life insurance policies. It provides an easy-to-use online experience, personalized quotes, and tools to help individuals invest in their future and protect their families. The service emphasizes affordability, transparency, and customer support throughout the policy lifecycle.
layout: provider
modified: '2026-12-10'
name: Amplify
nav: Providers
network: true
overview: 'Amplify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Life Insurance, Fintech, and Health.


  Amplify''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Amplify Domain Security
  slug: beamplify-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: beamplify-com
tags:
- Company
- Insurance
- Life Insurance
- Fintech
- Health
website: https://www.getamplifylife.com/
---
