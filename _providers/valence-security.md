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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Valence Security REST API enables integration with the Valence platform for ingesting security data from custom sources, exporting alerts and audit logs, and configuring security monitoring via th
  name: Valence Security API
  slug: valence-security-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/valence-security/plans/valence-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/valence-security-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/valence-security/rate-limits/valence-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/valence-security-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/valence-security/finops/valence-security-finops.yml
  title: ''
  type: FinOps
  url: finops/valence-security-finops.yml
- group: auth
  href: https://artifacts.apis.io/valence-security/security/valence-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/valence-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/valence-security/security/valence-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valence-security-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/valencesec
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valence-security
- group: company
  title: ''
  type: Website
  url: https://www.valencesecurity.com
- group: company
  title: ''
  type: Blog
  url: https://www.valencesecurity.com/resources/blogs
- group: docs
  title: ''
  type: Documentation
  url: https://www.valencesecurity.com/resources
- group: other
  title: ''
  type: Connector Studio
  url: https://www.valencesecurity.com/solutions/valence-connector-studio
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/valence-security/refs/heads/main/json-schema/valence-security-alert-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/valence-security/refs/heads/main/json-schema/valence-security-integration-schema.json
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/valence-security/refs/heads/main/json-ld/valence-security-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/valence-security/refs/heads/main/vocabulary/valence-security-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.valencesecurity.com/partners
- group: other
  href: https://artifacts.apis.io/valence-security/compliance/valence-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/valence-security-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/valencesec/zenops-skills-lior-haruvi
created: '2026-03-27'
description: Valence Security is the leader in SaaS and AI Security, built for the agentic era. The platform provides SaaS security posture management (SSPM), AI security posture management (AI-SPM), identity threat detection and response (ITDR), and risk remediation across 175+ SaaS and AI applications including Microsoft 365, Google Workspace, Salesforce, Okta, GitHub, OpenAI, and Anthropic.
examples:
- key_count: 2
  name: Valence Security Alert Example
  slug: valence-security-alert-example
finops:
- has_sources: false
  method: generated
  name: Valence Security Finops
  primary_unit: request
  service_category: API
  slug: valence-security-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/valence-security.png
json_schemas:
- name: Valence Security Alert
  property_count: 13
  slug: valence-security-alert
- name: Valence Security SaaS Integration
  property_count: 10
  slug: valence-security-integration
json_structures:
- name: Valence Security Alert Structure
  property_count: 0
  slug: valence-security-alert-structure
jsonld:
- class_count: 16
  name: Valence Security Context
  property_count: 0
  slug: valence-security-context
layout: provider
modified: '2026-05-03'
name: Valence Security
nav: Providers
network: true
overview: 'Valence Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SaaS Security, SSPM, AI Security, Identity Security, and ITDR.


  The Valence Security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Valence Security''s developer surface includes engineering blog, documentation, and 16 more developer resources.'
plans:
- name: Valence Security Plans Pricing
  plan_count: 3
  slug: valence-security-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Valence Security Rate Limits
  slug: valence-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Valence Security — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: valence-security-jsonschema-spectral-rules
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 19.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 17.9
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valence-security/valence-security-2026-06-20T200753.png
security:
- kind: domain-security
  name: Valence Security Domain Security
  slug: valence-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Valence Security Trust Center
  slug: valence-security-trust-center
  summary_line: SOC 2
slug: valence-security
tags:
- SaaS Security
- SSPM
- AI Security
- Identity Security
- ITDR
- Posture Management
- Risk Remediation
website: https://www.valencesecurity.com
---
