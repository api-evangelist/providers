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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Uncovr Agentic Access
  operation_count: 1
  slug: uncovr-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.uncovr.ai
  baseurl_source: declared
  description: The Inference (V3, Backwards Compatible) API from Uncovr — 1 operation(s) for inference (v3, backwards compatible).
  name: Uncovr Inference (V3, Backwards Compatible) API
  slug: uncovr-inference-v3-backwards-compatible-api
artifact_total: 7
collections:
- collection_type: open
  name: Uncovr Inference (V3, Backwards Compatible) Inference (V3, Backwards Compatible) Inference (V3, Backwards Compatible) API
  slug: open-uncovr-inference-v3-backwards-compatible-api
common:
- group: other
  href: https://artifacts.apis.io/uncovr/overlays/uncovr-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uncovr-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/uncovr/agentic-access/uncovr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uncovr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uncovr/authentication/uncovr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uncovr-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.uncovr.ai/
- group: agent
  href: https://artifacts.apis.io/uncovr/llms/uncovr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uncovr-llms.txt
- group: agent
  href: https://artifacts.apis.io/uncovr/well-known/uncovr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uncovr-well-known.yml
- group: auth
  href: https://artifacts.apis.io/uncovr/security/uncovr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uncovr-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uncovr.ai/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uncovr.ai/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.uncovr.ai/contact
- group: company
  title: ''
  type: Careers
  url: https://www.uncovr.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uncovr-uncover/
- group: agent
  href: https://artifacts.apis.io/uncovr/mcp/uncovr-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/uncovr-mcp.yml
- group: design
  href: https://artifacts.apis.io/uncovr/errors/uncovr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uncovr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uncovr/conformance/uncovr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uncovr-conformance.yml
- group: design
  href: https://artifacts.apis.io/uncovr/conventions/uncovr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uncovr-conventions.yml
- group: design
  href: https://artifacts.apis.io/uncovr/data-model/uncovr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uncovr-data-model.yml
- group: agent
  href: https://artifacts.apis.io/uncovr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/uncovr/terms/uncovr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uncovr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uncovr/privacy/uncovr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uncovr-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/uncovr/data-license/uncovr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uncovr-data-license.yml
created: '2026-07-17'
description: Uncovr is a surgical AI company building a foundation model for surgery. Its platform captures video from any operating-room source (laparoscopic, robotic, or other devices), analyzes procedures in real time, and automatically generates operative reports, CPT billing codes, and structured clinical intelligence, with a zero-PHI on-device anonymization architecture and EHR integration. Uncovr publishes no developer portal or SDKs, but serves a live OpenAPI 3.1 inference API (with Swagger UI) at api.uncovr.ai, and publishes an llms.txt on its website.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uncovr.png
layout: provider
modified: '2026-07-21'
name: Uncovr
nav: Providers
network: true
overview: 'Uncovr publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Inference (V3, Backwards Compatible) API. Tagged areas include Company, Healthcare, Surgery, Artificial Intelligence, and Computer Vision.


  The Uncovr catalog on APIs.io includes 1 Spectral governance ruleset.


  Uncovr''s developer surface includes authentication, support, and 19 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Uncovr API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: uncovr-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 12.1
      score: 14.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.25
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 18.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uncovr/uncovr-2026-09-02T164853.png
security:
- kind: authentication
  name: Uncovr Authentication
  slug: uncovr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Uncovr Domain Security
  slug: uncovr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Generate an operative report from surgical embeddings
  slug: uncovr-generate-operative-report
  url: https://artifacts.apis.io/uncovr/skills/uncovr-generate-operative-report.md
slug: uncovr
tags:
- Company
- Healthcare
- Surgery
- Artificial Intelligence
- Computer Vision
- Medical Documentation
- Medical Billing
- Clinical Intelligence
website: https://www.uncovr.ai/
---
