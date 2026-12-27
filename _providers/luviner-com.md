---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Luviner Agentic Access
  operation_count: 12
  slug: luviner-com-agentic-access
  summary_line: 12 operations · 8 acting
api_count: 1
apis:
- baseURL: https://luviner.com/api/v1
  baseurl_source: declared
  description: Usage and billing
  name: Luviner Account API
  slug: luviner-com-account-api
- baseURL: https://luviner.com/api/v1
  baseurl_source: declared
  description: Browse available engines and failure modes
  name: Luviner Catalog API
  slug: luviner-com-catalog-api
- baseURL: https://luviner.com/api/v1
  baseurl_source: declared
  description: Score samples and classify data
  name: Luviner Inference API
  slug: luviner-com-inference-api
- baseURL: https://luviner.com/api/v1
  baseurl_source: declared
  description: Manage trained models
  name: Luviner Models API
  slug: luviner-com-models-api
- baseURL: https://luviner.com/api/v1
  baseurl_source: declared
  description: Generate realistic industrial failure data
  name: Luviner Synthetic Data API
  slug: luviner-com-synthetic-data-api
- baseURL: https://luviner.com/api/v1
  baseurl_source: declared
  description: Train anomaly detectors and classifiers
  name: Luviner Training API
  slug: luviner-com-training-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/luviner-com/capabilities/luviner-com-capability-edges.yml
  title: Luviner Business Capability Map
  type: CapabilityMap
  url: capabilities/luviner-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/luviner-com/agentic-access/luviner-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/luviner-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/luviner-com/plans/luviner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/luviner-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/luviner-com/rules/luviner-com-rules.yml
  title: ''
  type: Spectral
  url: rules/luviner-com-rules.yml
- group: design
  href: https://artifacts.apis.io/luviner-com/json-ld/luviner-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/luviner-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/luviner-com/vocabulary/luviner-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/luviner-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/luviner-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/luviner-com/data-model/luviner-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/luviner-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/luviner-com/conformance/luviner-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/luviner-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/luviner-com/llms/luviner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luviner-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/luviner-com/well-known/luviner-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/luviner-com-security.txt
- group: agent
  href: https://artifacts.apis.io/luviner-com/well-known/luviner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/luviner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/luviner-com/hosts/luviner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luviner-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://luviner.com/en/terms
- group: auth
  title: ''
  type: Security
  url: https://luviner.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://luviner.com/en/privacy
- group: start
  title: ''
  type: Login
  url: https://luviner.com/en/login
- group: docs
  title: ''
  type: Documentation
  url: https://luviner.com/en/docs
- group: company
  title: ''
  type: Blog
  url: https://luviner.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://luviner.com/en/docs/shield-quickstart
- group: auth
  href: https://artifacts.apis.io/luviner-com/authentication/luviner-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/luviner-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/luviner-com/security/luviner-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/luviner-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/luviner-com/security/luviner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luviner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://luviner.com/
created: '2026-11-17'
description: Luviner provides self‑hosted bot protection for websites, shielding them from malicious traffic waves, bots, and attacks. Their Shield product runs on the customer’s server, learning normal traffic patterns locally and blocking unwanted requests without routing through a cloud. The solution offers features like HTTP flood protection, AI crawler blocking, GDPR‑compliant bot protection, and detailed attack analytics. Luviner is based in Parma, Italy, and targets businesses seeking on‑premise web security.
image: https://luviner.com/og-shield.png
json_schemas:
- name: AnomalyResult
  property_count: 5
  slug: luviner-com-anomaly-result
- name: GenerateDatasetRequest
  property_count: 6
  slug: luviner-com-generate-dataset-request
- name: GenerateSyntheticRequest
  property_count: 6
  slug: luviner-com-generate-synthetic-request
- name: SyntheticResult
  property_count: 8
  slug: luviner-com-synthetic-result
- name: TrainAnomalyRequest
  property_count: 6
  slug: luviner-com-train-anomaly-request
- name: TrainClassifierRequest
  property_count: 7
  slug: luviner-com-train-classifier-request
jsonld:
- class_count: 17
  name: Luviner Com Context
  property_count: 48
  slug: luviner-com-context
layout: provider
modified: '2026-11-17'
name: Luviner
nav: Providers
network: true
overview: 'Luviner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Catalog API, Inference API, and 3 more. Tagged areas include Security, Bot Protection, Self-Hosted, Web Security, and Italy.


  The Luviner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Luviner''s developer surface includes documentation, engineering blog, getting-started guide, authentication, and 20 more developer resources.'
plans:
- name: Luviner Plans Pricing
  plan_count: 3
  slug: luviner-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Luviner API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 1
  slug: luviner-com-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.84
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 36.6
    discoverability: 83.9
    operational_transparency: 9.5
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
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/luviner-com/luviner-com-2026-12-08T225548.png
security:
- kind: authentication
  name: Luviner Authentication
  slug: luviner-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Luviner Domain Security
  slug: luviner-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Luviner Vulnerability Disclosure
  slug: luviner-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: luviner-com-synthetic-data-workflow
  slug: luviner-com-synthetic-data-workflow
  url: https://artifacts.apis.io/luviner-com/skills/luviner-com-synthetic-data-workflow.md
slug: luviner-com
tags:
- Security
- Bot Protection
- Self-Hosted
- Web Security
- Italy
website: https://luviner.com/
---
