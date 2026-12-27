---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 1
apis:
- description: Anoria does not publish a public developer API, SDK, or documentation. The company provides a wearable device service accessed via proprietary apps.
  name: Anoria API
  slug: anoria-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/anoria/hosts/anoria-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anoria-hosts.yml
- group: build
  href: https://artifacts.apis.io/anoria/integrations/anoria-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anoria-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anoria/vendors/anoria-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anoria-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anoria.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anoria.com/privacy
- group: auth
  href: https://artifacts.apis.io/anoria/security/anoria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anoria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anoria.com
- group: start
  title: ''
  type: SignUp
  url: https://www.anoria.com
coverage:
  checked: '2026-12-08'
  detail: Anoria provides no public developer API, SDK, or documentation.
  evidence:
  - status: 200
    url: https://www.anoria.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Anoria is a Y Combinator (Spring 2026) human-interaction company building a wearable bracelet for the EQ era that measures and tracks emotional states in real time. The device uses the company's proprietary SOMI (state-of-mind inference) model to correlate roughly 150 audio and biometric signals into a "Flow Score" that reflects a user's energy, mood, and focus, then explains why the user feels that way and what they can do about it. Anoria targets founders and creatives who treat their mental state as a performance asset, with the goal of making emotional intelligence trainable. As of mid-2026 the company is an early-stage prototype running an early-access waitlist; it publishes no public developer API, SDK, or documentation yet, so this API Evangelist profile captures verified company identity only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anoria.png
layout: provider
modified: '2026-07-17'
name: Anoria
nav: Providers
network: true
overview: 'Anoria is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wearables, Emotional Intelligence, Biometrics, and Health.


  Anoria''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 12.1
      score: 7.9
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.62
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anoria/anoria-2026-07-25T200306.png
security:
- kind: domain-security
  name: Anoria Domain Security
  slug: anoria-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anoria
tags:
- Company
- Wearables
- Emotional Intelligence
- Biometrics
- Health
- Hardware
- Consumer
- Artificial Intelligence
- Y Combinator
website: https://www.anoria.com
---
