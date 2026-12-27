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
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Noogat note-taking service, documented at the developer portal.
  name: Noogat API
  slug: noogat-api
- baseURL: https://app.noogat.app
  baseurl_source: declared
  description: 'Noogat API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Noogat API
  slug: noogat-app-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/noogat-app/plans/noogat-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noogat-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/noogat-app/rules/noogat-app-rules.yml
  title: ''
  type: Spectral
  url: rules/noogat-app-rules.yml
- group: design
  href: https://artifacts.apis.io/noogat-app/vocabulary/noogat-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/noogat-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/noogat-app/conformance/noogat-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noogat-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/noogat-app/llms/noogat-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noogat-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/noogat-app/well-known/noogat-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noogat-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/noogat-app/hosts/noogat-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noogat-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/noogat-app/vendors/noogat-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/noogat-app-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://noogat.app/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://noogat.app/developers/
- group: auth
  href: https://artifacts.apis.io/noogat-app/security/noogat-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noogat-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noogat.app/
- group: docs
  title: ''
  type: Documentation
  url: https://noogat.app/mcp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noogat.app/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noogat.app/terms/
coverage:
  checked: '2026-11-19'
  detail: Developer portal provides only HTML documentation without a downloadable OpenAPI spec.
  evidence:
  - status: 404
    url: https://api.noogat.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Noogat is a voice‑note app that captures fleeting thoughts instantly via Siri or manual entry. It uses AI for auto‑tagging and semantic search, letting users find notes across iPhone, iPad, and web. The service is free for iPhone, offers a Pro tier, and emphasizes privacy, never selling data or showing ads.
image: https://noogat.app/assets/og-image.png
layout: provider
modified: '2026-11-19'
name: Noogat
nav: Providers
network: true
overview: 'Noogat is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Voice Notes, Artificial Intelligence, Productivity, iOS, and Privacy.


  The Noogat catalog on APIs.io includes 1 Spectral governance ruleset.


  Noogat''s developer surface includes pricing, documentation, and 13 more developer resources.'
plans:
- name: Noogat Plans Pricing
  plan_count: 2
  slug: noogat-app-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Noogat API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: noogat-app-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 24.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.56
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Noogat Domain Security
  slug: noogat-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: noogat-app
tags:
- Voice Notes
- Artificial Intelligence
- Productivity
- iOS
- Privacy
website: https://noogat.app/
---
