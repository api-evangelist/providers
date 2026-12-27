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
  - '{''url'': ''https://www.wing.security'', ''status'': 308, ''note'': ''declared website redirects to https://withwings.ai/ — a different registrable domain (wing.security -> withwings.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Wing Security platform API provides programmatic access to SaaS discovery, risk assessment, identity threat detection, and remediation capabilities. The platform supports webhook integrations and '
  name: Wing Security Platform API
  slug: wing-security-platform-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/wing-security/plans/wing-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wing-security-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wing-security/rate-limits/wing-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wing-security-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wing-security/finops/wing-security-finops.yml
  title: ''
  type: FinOps
  url: finops/wing-security-finops.yml
- group: auth
  href: https://artifacts.apis.io/wing-security/security/wing-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wing-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wing-security/security/wing-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wing-security-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wing-security
- group: company
  title: Wing Security
  type: Website
  url: https://www.wing.security
- group: docs
  title: Wing Security Resources
  type: Documentation
  url: https://www.wing.security/resources
- group: other
  title: Wing Security Platform
  type: Platform
  url: https://wing.security/platform/
- group: company
  title: Wing Security Blog
  type: Blog
  url: https://wing.security/blog/
- group: auth
  title: Wing Security Trust Center
  type: TrustCenter
  url: https://trust.wing.security/
- group: design
  title: Wing Security JSON-LD Context
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/wing-security/refs/heads/main/json-ld/wing-security-context.jsonld
- group: design
  title: Wing Security Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/wing-security/refs/heads/main/vocabulary/wing-security-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://wing.security/partners/
- group: other
  href: https://artifacts.apis.io/wing-security/compliance/wing-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wing-security-compliance.yml
created: '2026-03-27'
description: Wing Security is an AI security platform providing automated discovery, risk assessment, and governance of AI agents, SaaS applications, and app-to-app integrations. The platform delivers SaaS Security Posture Management (SSPM), Identity Threat Detection and Response (ITDR), and continuous observability for AI tools across enterprise environments.
examples:
- key_count: 13
  name: Wing Security Saas App Example
  slug: wing-security-saas-app-example
finops:
- has_sources: false
  method: generated
  name: Wing Security Finops
  primary_unit: request
  service_category: API
  slug: wing-security-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wing-security.png
json_schemas:
- name: AI Agent
  property_count: 14
  slug: wing-security-ai-agent
- name: SaaS Application
  property_count: 13
  slug: wing-security-saas-app
json_structures:
- name: Wing Security Ai Agent Structure
  property_count: 0
  slug: wing-security-ai-agent-structure
- name: Wing Security Saas App Structure
  property_count: 0
  slug: wing-security-saas-app-structure
jsonld:
- class_count: 26
  name: Wing Security Context
  property_count: 0
  slug: wing-security-context
layout: provider
modified: '2026-05-03'
name: Wing Security
nav: Providers
network: true
overview: 'Wing Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Security, Identity Threat Detection, ITDR, SaaS Security, and SSPM.


  The Wing Security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wing Security''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Wing Security Plans Pricing
  plan_count: 3
  slug: wing-security-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Wing Security Rate Limits
  slug: wing-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wing Security — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wing-security-jsonschema-spectral-rules
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 14.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wing-security/wing-security-2026-06-20T201514.png
security:
- kind: domain-security
  name: Wing Security Domain Security
  slug: wing-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Wing Security Trust Center
  slug: wing-security-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: wing-security
tags:
- AI Security
- Identity Threat Detection
- ITDR
- SaaS Security
- SSPM
- Supply Chain Security
website: https://www.wing.security
---
