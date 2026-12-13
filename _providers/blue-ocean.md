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
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: API for BlueOcean platform providing marketing insights and AI-driven data.
  name: BlueOcean API
  slug: blueocean-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/blue-ocean/hosts/blue-ocean-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blue-ocean-hosts.yml
- group: auth
  href: https://artifacts.apis.io/blue-ocean/security/blue-ocean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-ocean-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.blueocean.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blueocean.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blueocean.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.blueocean.ai/blog
- group: start
  title: ''
  type: Demo
  url: https://www.blueocean.ai/demo
- group: operate
  title: ''
  type: FAQ
  url: https://www.blueocean.ai/faq
coverage:
  checked: '2026-11-30'
  detail: The provider's documentation site does not publish any OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.blueocean.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: BlueOcean provides context-aware AI for marketers, delivering brand, competitor, and market insights to help businesses make smarter, faster decisions. Their platform aggregates data to boost confidence in marketing strategies, trusted by major global brands. The service offers demos, detailed resources, and a focus on AI-driven market intelligence.
layout: provider
modified: '2026-11-29'
name: Blue Ocean
nav: Providers
network: true
overview: 'Blue Ocean is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing, Analytics, and Software-as-a-Service.


  Blue Ocean''s developer surface includes documentation, engineering blog, FAQ, and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blue Ocean Domain Security
  slug: blue-ocean-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blue-ocean
tags:
- Company
- Artificial Intelligence
- Marketing
- Analytics
- Software-as-a-Service
---
