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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://artemis.sydera.ai
  baseurl_source: declared
  description: SyderaAI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: SyderaAI API
  slug: sydera-ai-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/sydera-ai/rules/sydera-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sydera-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sydera-ai/vocabulary/sydera-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sydera-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sydera-ai/conformance/sydera-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sydera-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sydera-ai/llms/sydera-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sydera-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sydera-ai/well-known/sydera-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sydera-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sydera-ai/hosts/sydera-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sydera-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sydera-ai/vendors/sydera-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sydera-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://sydera.ai/signup
- group: auth
  href: https://artifacts.apis.io/sydera-ai/security/sydera-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sydera-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sydera.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://sydera.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://sydera.ai/tarifs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sydera.ai/confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sydera.ai/mentions-legales
coverage:
  checked: '2026-11-26'
  detail: Documentation is provided as HTML pages without a machine‑readable OpenAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://sydera.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: SyderaAI provides AI‑driven pricing software for pharmacies, offering tools like PriceCraft to optimise drug pricing and Artemis to integrate sales data into intelligent analytics. Based in Paris, the platform combines SaaS solutions for healthcare retailers, delivering real‑time price recommendations, market intelligence, and automated decision support to improve profitability and compliance.
image: https://sydera.ai/og-image.png?v=3
layout: provider
modified: '2026-11-26'
name: SyderaAI
nav: Providers
network: true
overview: 'SyderaAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Pricing, Pharmacy, and Healthcare.


  The SyderaAI catalog on APIs.io includes 1 Spectral governance ruleset.


  SyderaAI''s developer surface includes signup flow, documentation, pricing, and 11 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: SyderaAI API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: sydera-ai-rules
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 22.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 22.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SyderaAI Domain Security
  slug: sydera-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sydera-ai
tags:
- Company
- Artificial Intelligence
- Pricing
- Pharmacy
- Healthcare
website: https://sydera.ai/
---
