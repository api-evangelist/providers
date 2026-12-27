---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CercoLavoro.com Agentic Access
  operation_count: 1
  slug: cercolavoro-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.cercolavoro.com/api/v1
  baseurl_source: declared
  description: The Cerca Offerte API from CercoLavoro.com, for cerca offerte.
  name: CercoLavoro.com Cerca Offerte API
  slug: cercolavoro-com-cerca-offerte-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/cercolavoro-com/capabilities/cercolavoro-com-capability-edges.yml
  title: CercoLavoro.com Business Capability Map
  type: CapabilityMap
  url: capabilities/cercolavoro-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/cercolavoro-com/vocabulary/cercolavoro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cercolavoro-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cercolavoro-com/errors/cercolavoro-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cercolavoro-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/cercolavoro-com/agentic-access/cercolavoro-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cercolavoro-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cercolavoro-com/rules/cercolavoro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cercolavoro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cercolavoro-com/conformance/cercolavoro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cercolavoro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cercolavoro-com/llms/cercolavoro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cercolavoro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cercolavoro-com/well-known/cercolavoro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cercolavoro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cercolavoro-com/hosts/cercolavoro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cercolavoro-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cercolavoro-com/security/cercolavoro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cercolavoro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cercolavoro.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cercolavoro.com/docs/api/cerca_offerte.md
- group: docs
  title: ''
  type: APIReference
  url: https://www.cercolavoro.com/docs/api/openapi.yaml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cercolavoro.com/informativa-privacy-candidati
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cercolavoro.com/informativa-privacy-aziende
- group: operate
  title: ''
  type: Support
  url: https://www.cercolavoro.com/supporto-privacy-gdpr-candidati-personale-dipendente
created: '2026-11-29'
description: CercoLavoro.com is an Italian job offers portal operated by WRP srl since 2000. It offers a free public API that returns active job postings across Italy, formatted as schema.org JobPosting objects. The API requires no authentication and is documented with a markdown guide and a full OpenAPI specification. It supports AI‑driven matching between candidates and employers while complying with GDPR and providing clear support resources for developers.
image: https://static.cercolavoro.com/img/cercolavoro_logo_600.png
layout: provider
modified: '2026-11-29'
name: CercoLavoro.com
nav: Providers
network: true
overview: 'CercoLavoro.com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Cerca Offerte API. Tagged areas include Job Search, Italy, Recruiting, and Free.


  The CercoLavoro.com catalog on APIs.io includes 1 Spectral governance ruleset.


  CercoLavoro.com''s developer surface includes documentation, API reference, support, and 13 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: CercoLavoro.com API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: cercolavoro-com-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 29.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.01
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 44.7
    developer_ergonomics: 20.9
    discoverability: 82.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cercolavoro-com/cercolavoro-com-2026-12-08T195730.png
security:
- kind: domain-security
  name: CercoLavoro.com Domain Security
  slug: cercolavoro-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cercolavoro-com
tags:
- Job Search
- Italy
- Recruiting
- Free
website: https://www.cercolavoro.com
---
