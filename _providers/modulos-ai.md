---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Modulos Agentic Access
  operation_count: 10
  slug: modulos-ai-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.modulos.ai
  baseurl_source: declared
  description: Demo time slot lookup and confirmation
  name: Modulos Booking API
  slug: modulos-ai-booking-api
- baseURL: https://www.modulos.ai
  baseurl_source: declared
  description: Read-only published facts for vendor evaluation
  name: Modulos Evaluation API
  slug: modulos-ai-evaluation-api
- baseURL: https://www.modulos.ai
  baseurl_source: declared
  description: Open-ended demo requests
  name: Modulos Leads API
  slug: modulos-ai-leads-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/modulos-ai/agentic-access/modulos-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modulos-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/modulos-ai/rules/modulos-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/modulos-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/modulos-ai/json-ld/modulos-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/modulos-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/modulos-ai/vocabulary/modulos-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/modulos-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/modulos-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/modulos-ai/data-model/modulos-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modulos-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/modulos-ai/changelog/modulos-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/modulos-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.modulos.ai/
- group: design
  href: https://artifacts.apis.io/modulos-ai/errors/modulos-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modulos-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modulos-ai/conformance/modulos-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modulos-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/modulos-ai/llms/modulos-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modulos-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/modulos-ai/hosts/modulos-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modulos-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/modulos-ai/vendors/modulos-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modulos-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modulos.ai/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.modulos.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modulos.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.modulos.ai/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.modulos.ai/resources/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.modulos.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.modulos.ai/guide/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.modulos.ai/
- group: auth
  href: https://artifacts.apis.io/modulos-ai/security/modulos-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/modulos-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/modulos-ai/security/modulos-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modulos-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modulos.ai/
created: '2026-11-19'
description: Modulos provides an AI governance platform that quantifies risks in monetary terms, helping enterprises shift from reactive compliance to proactive, value‑driven management across the AI lifecycle. Founded in 2018 and based in Zurich, Switzerland, Modulos offers ISO 42001‑certified solutions, integrates EU AI Act, NIST AI RMF frameworks, and delivers continuous monitoring, risk management, and evidence collection through a unified governance graph with human‑in‑the‑loop AI agents.
image: https://bclcdwrltnjawehbgbpi.supabase.co/storage/v1/object/public/media-library/og-images/homepage-og-1770302886027.png
json_schemas:
- name: BookRequest
  property_count: 5
  slug: modulos-ai-book-request
- name: Capabilities
  property_count: 2
  slug: modulos-ai-capabilities
- name: Comparison
  property_count: 8
  slug: modulos-ai-comparison
- name: FitRequest
  property_count: 4
  slug: modulos-ai-fit-request
- name: FitResponse
  property_count: 5
  slug: modulos-ai-fit-response
- name: TrustEvidence
  property_count: 7
  slug: modulos-ai-trust-evidence
jsonld:
- class_count: 17
  name: Modulos Ai Context
  property_count: 46
  slug: modulos-ai-context
layout: provider
modified: '2026-11-19'
name: Modulos
nav: Providers
network: true
overview: 'Modulos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Booking API, Evaluation API, and Leads API. Tagged areas include Company, AI Governance, Enterprise, ISO 42001, and Risk Management.


  The Modulos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Modulos'' developer surface includes changelog, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Modulos API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: modulos-ai-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 15.7
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Modulos Authentication
  slug: modulos-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Modulos Domain Security
  slug: modulos-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Modulos Trust Center
  slug: modulos-ai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: demo-skill
  slug: modulos-ai-demo-skill
  url: https://artifacts.apis.io/modulos-ai/skills/modulos-ai-demo-skill.md
- name: modulos-ai-evaluate-vendor
  slug: modulos-ai-evaluate-vendor
  url: https://artifacts.apis.io/modulos-ai/skills/modulos-ai-evaluate-vendor.md
slug: modulos-ai
tags:
- Company
- AI Governance
- Enterprise
- ISO 42001
- Risk Management
website: https://modulos.ai/
---
