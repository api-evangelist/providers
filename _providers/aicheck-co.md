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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://aicheck.co
  baseurl_source: declared
  description: AI Check API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: AI Check API
  slug: aicheck-co-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aicheck-co/plans/aicheck-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aicheck-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aicheck-co/rules/aicheck-co-rules.yml
  title: ''
  type: Spectral
  url: rules/aicheck-co-rules.yml
- group: design
  href: https://artifacts.apis.io/aicheck-co/json-ld/aicheck-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aicheck-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/aicheck-co/vocabulary/aicheck-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aicheck-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aicheck-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aicheck-co/data-model/aicheck-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aicheck-co-data-model.yml
- group: build
  href: https://artifacts.apis.io/aicheck-co/cli/aicheck-co-cli.yml
  title: ''
  type: CLI
  url: cli/aicheck-co-cli.yml
- group: design
  href: https://artifacts.apis.io/aicheck-co/conformance/aicheck-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aicheck-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aicheck-co/llms/aicheck-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aicheck-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/aicheck-co/well-known/aicheck-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aicheck-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/aicheck-co/hosts/aicheck-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aicheck-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/aicheck-co/vendors/aicheck-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aicheck-co-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://aicheck.co/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aicheck.co/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://aicheck.co/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aicheck.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://aicheck.co/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://aicheck.co/press
- group: start
  title: ''
  type: Login
  url: https://aicheck.co/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aicheck.co/use-cases/developers
- group: company
  title: ''
  type: Blog
  url: https://aicheck.co/blog
- group: auth
  href: https://artifacts.apis.io/aicheck-co/security/aicheck-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aicheck-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aicheck.co
- group: docs
  title: ''
  type: Documentation
  url: https://aicheck.co/integrations/rest
coverage:
  checked: '2026-12-13'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://aicheck.co/integrations/rest
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: AI Check provides AI‑content detection for text, PDFs, DOCX and TXT files. Users can POST documents to the REST endpoint /api/v1/check with a Bearer API key and receive a JSON label, explanation and usage quota. The service offers a free tier without account registration and detailed documentation at /integrations/rest. It aims to help identify AI‑generated content in various document formats with clear signals and explanations.
image: https://aicheck.co/social/home.jpg
json_schemas:
- name: PostApiV1CheckRequest
  property_count: 2
  slug: aicheck-co-post-api-v1-check-request
- name: PostApiV1CheckResponse
  property_count: 6
  slug: aicheck-co-post-api-v1-check-response
jsonld:
- class_count: 2
  name: Aicheck Co Context
  property_count: 8
  slug: aicheck-co-context
layout: provider
modified: '2026-12-13'
name: AI Check
nav: Providers
network: true
overview: 'AI Check is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Content Detection, Text Analysis, Document Processing, and REST API.


  The AI Check catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI Check''s developer surface includes CLI, support, pricing, engineering blog, documentation, and 19 more developer resources.'
plans:
- name: AI Check Plans Pricing
  plan_count: 4
  slug: aicheck-co-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: AI Check API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: aicheck-co-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 39.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.45
  coverage:
    artifact_dirs: 19
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AI Check Domain Security
  slug: aicheck-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aicheck-co
tags:
- Artificial Intelligence
- Content Detection
- Text Analysis
- Document Processing
- REST API
website: https://aicheck.co
---
