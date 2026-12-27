---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: BASE_URL
  baseurl_source: declared
  description: The Fetch Results API from Qure.ai — 3 operation(s) for fetch results.
  name: Qure.ai Fetch Results API
  slug: qure.ai-fetch-results-api
- baseURL: BASE_URL
  baseurl_source: declared
  description: The Initiate Computation API from Qure.ai — 1 operation(s) for initiate computation.
  name: Qure.ai Initiate Computation API
  slug: qure.ai-initiate-computation-api
- baseURL: BASE_URL
  baseurl_source: declared
  description: The Upload DICOMs API from Qure.ai — 1 operation(s) for upload dicoms.
  name: Qure.ai Upload DICOMs API
  slug: qure.ai-upload-dicoms-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/qure.ai/capabilities/qure.ai-capability-edges.yml
  title: Qure.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/qure.ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/qure.ai/overlays/qure.ai-platform-api-xray-v2-er-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qure.ai-platform-api-xray-v2-er-overlay.yaml
- group: other
  href: https://artifacts.apis.io/qure.ai/overlays/qure.ai-platform-api-xray-ct-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qure.ai-platform-api-xray-ct-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.qure.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qure.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.qure.ai/readme/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qure.ai/readme/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.qure.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.qure.ai/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.qure.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qureai
- group: start
  title: ''
  type: SignUp
  url: https://app.qure.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qure.ai/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qure.ai/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.qure.ai/regulatory-and-privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qure.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://documentation.qure.ai/release-notes
- group: operate
  href: https://artifacts.apis.io/qure.ai/changelog/qure.ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qure.ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/qure.ai/lifecycle/qure.ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qure.ai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/qure.ai/authentication/qure.ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qure.ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/qure.ai/conventions/qure.ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qure.ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/qure.ai/conformance/qure.ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qure.ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/qure.ai/errors/qure.ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qure.ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qure.ai/data-model/qure.ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qure.ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/qure.ai/security/qure.ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qure.ai-domain-security.yml
- group: build
  href: https://artifacts.apis.io/qure.ai/packages/qure.ai-packages.yml
  title: ''
  type: Packages
  url: packages/qure.ai-packages.yml
- group: commercial
  href: https://artifacts.apis.io/qure.ai/plans/qure.ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qure.ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qure.ai/rate-limits/qure.ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qure.ai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/qure.ai/llms/qure.ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qure.ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/qure.ai/mcp/qure.ai-mcp.yml
  title: ''
  type: MCPServerCandidate
  url: mcp/qure.ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qure.ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/qure.ai/well-known/qure.ai-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/qure.ai-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/qure.ai/terms/qure.ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qure.ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qure.ai/privacy/qure.ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qure.ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qure.ai/compliance/qure.ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qure.ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/qure.ai/eligibility/qure.ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qure.ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qure.ai/ai-preferences/qure.ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qure.ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qure.ai/data-license/qure.ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qure.ai-data-license.yml
created: '2026-08-26'
description: Qure.ai is a healthcare artificial-intelligence company, founded in 2016 and headquartered in Mumbai, India, that builds regulator-cleared deep-learning software for medical imaging. Its products read chest X-rays (qXR), head and chest CT (qER, qCT), and musculoskeletal X-rays (qMSK) to detect, quantify and triage findings such as tuberculosis, lung nodules, intracranial hemorrhage, midline shift, cranial fracture, pneumothorax and pleural effusion, typically in under a minute. The company exposes these models to partners through the Qure Platform API, a token-authenticated DICOM ingest and results-retrieval REST interface documented at docs.qure.ai, alongside an on-premises Gateway deployment and the Qure.ai clinical app. Qure.ai holds multiple US FDA 510(k) clearances and EU MDR/MDD CE certifications and reports deployment across more than 85 countries.
finops:
- has_sources: true
  method: derived
  name: Qure.ai Finops
  primary_unit: ''
  service_category: ''
  slug: qure.ai-finops
  template: true
image: https://www.qure.ai/favicon.ico
layout: provider
modified: '2026-08-26'
name: Qure.ai
nav: Providers
network: true
overview: 'Qure.ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Fetch Results API, Initiate Computation API, and Upload DICOMs API. Tagged areas include Artificial Intelligence, Healthcare, Medical Imaging, Radiology, and Machine Learning.


  The Qure.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  Qure.ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 31 more developer resources.'
plans:
- name: Qure.ai Plans Pricing
  plan_count: 0
  slug: qure.ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Qure.ai Rate Limits
  slug: qure.ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Qure.ai API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 2
  slug: qure.ai-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.66
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 47.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 53.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/qure.ai/qure.ai-2026-09-02T152720.png
security:
- kind: authentication
  name: Qure.ai Authentication
  slug: qure.ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Qure.ai Domain Security
  slug: qure.ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: qure-chest-xray-triage
  slug: qure.ai-chest-xray-triage
  url: https://artifacts.apis.io/qure.ai/skills/qure.ai-chest-xray-triage.md
- name: qure-head-ct-triage
  slug: qure.ai-head-ct-triage
  url: https://artifacts.apis.io/qure.ai/skills/qure.ai-head-ct-triage.md
slug: qure.ai
tags:
- Artificial Intelligence
- Healthcare
- Medical Imaging
- Radiology
- Machine Learning
- DICOM
- Diagnostics
- Clinical Decision Support
- Health Tech
- Company
website: https://www.qure.ai/
---
