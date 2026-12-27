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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Collectors Agentic Access
  operation_count: 6
  slug: collectors-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.psacard.com/publicapi
  baseurl_source: declared
  description: The PSA Public API Methods API from Collectors — 6 operation(s) for psa public api methods.
  name: Collectors PSA Public API Methods API
  slug: collectors-psa-public-api-methods-api
artifact_total: 15
collections:
- collection_type: open
  name: PSA Public PSA Public API Methods API
  slug: open-collectors-psa-public-api-methods-api
common:
- group: design
  href: https://artifacts.apis.io/collectors/rules/collectors-rules.yml
  title: ''
  type: Spectral
  url: rules/collectors-rules.yml
- group: design
  href: https://artifacts.apis.io/collectors/json-ld/collectors-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/collectors-context.jsonld
- group: design
  href: https://artifacts.apis.io/collectors/vocabulary/collectors-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/collectors-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/collectors/well-known/collectors-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/collectors-well-known.yml
- group: other
  href: https://artifacts.apis.io/collectors/hosts/collectors-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collectors-hosts.yml
- group: other
  href: https://artifacts.apis.io/collectors/vendors/collectors-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collectors-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.collectors.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.collectors.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.collectors.com/getting-started
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.collectors.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.collectors.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.psacard.com/publicapi/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://api.psacard.com/publicapi/swagger
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.psacard.com/publicapi
- group: start
  title: ''
  type: SignUp
  url: https://www.psacard.com/publicapi
- group: company
  title: ''
  type: Blog
  url: https://blog.collectors.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.collectors.com/collectorsuseragreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.collectors.com/privacypolicy
- group: auth
  href: https://artifacts.apis.io/collectors/authentication/collectors-authentication.yml
  title: ''
  type: Authentication
  url: authentication/collectors-authentication.yml
- group: design
  href: https://artifacts.apis.io/collectors/conventions/collectors-conventions.yml
  title: ''
  type: Conventions
  url: conventions/collectors-conventions.yml
- group: design
  href: https://artifacts.apis.io/collectors/errors/collectors-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/collectors-problem-types.yml
- group: design
  href: https://artifacts.apis.io/collectors/data-model/collectors-data-model.yml
  title: ''
  type: DataModel
  url: data-model/collectors-data-model.yml
- group: design
  href: https://artifacts.apis.io/collectors/lifecycle/collectors-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/collectors-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/collectors/conformance/collectors-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collectors-conformance.yml
- group: agent
  href: https://artifacts.apis.io/collectors/mcp/collectors-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/collectors-mcp.yml
- group: agent
  href: https://artifacts.apis.io/collectors/llms/collectors-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/collectors-llms.txt
- group: other
  href: https://artifacts.apis.io/collectors/overlays/collectors-psa-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/collectors-psa-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/collectors/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/collectors/agentic-access/collectors-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/collectors-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/collectors/security/collectors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collectors-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/collectors/terms/collectors-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collectors-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collectors/privacy/collectors-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collectors-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/collectors/eligibility/collectors-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collectors-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/collectors/ai-preferences/collectors-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/collectors-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/collectors/data-license/collectors-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/collectors-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: PSA Public API requires sign‑in to access documentation and endpoints.
  evidence:
  - status: 200
    url: https://www.psacard.com/publicapi
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Collectors Holdings, Inc. operates as the parent company for a portfolio of collectible‑focused brands, including PSA, PCGS, Beckett, SGC, and Card Ladder. The organization provides infrastructure that underpins authentication, grading, vaulting, and marketplace services for trading cards, coins, currency, and other memorabilia. Through its PSA brand, Collectors offers a public developer API that enables certificate verification, grading order submission, and access to population reports, secured via Bearer tokens. The company’s website presents its brands, leadership, values, news, and career opportunities, emphasizing its role in powering trust, security, and opportunity within the collectibles ecosystem.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/collectors.png
json_schemas:
- name: CertFileAppendModel
  property_count: 6
  slug: collectors-cert-file-append-model
- name: OrderProgress
  property_count: 9
  slug: collectors-order-progress
- name: PSASpecPopulationModel
  property_count: 4
  slug: collectors-psaspec-population-model
- name: PublicCertificationModel
  property_count: 2
  slug: collectors-public-certification-model
jsonld:
- class_count: 13
  name: Collectors Context
  property_count: 103
  slug: collectors-context
layout: provider
modified: '2026-10-06'
name: Collectors
nav: Providers
network: true
overview: 'Collectors publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: PSA Public API Methods API. Tagged areas include Company, Marketplace, Collectibles, Authentication, and Grading.


  The Collectors catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Collectors'' developer surface includes getting-started guide, documentation, API reference, signup flow, engineering blog, authentication, and 29 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Collectors API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: collectors-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 44.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.59
  coverage:
    artifact_dirs: 36
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 52.9
    discoverability: 76.8
    operational_transparency: 0.0
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/collectors/collectors-2026-07-25T210048.png
security:
- kind: authentication
  name: Collectors Authentication
  slug: collectors-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Collectors Domain Security
  slug: collectors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: collectors-certifications
  slug: collectors-certifications
  url: https://artifacts.apis.io/collectors/skills/collectors-certifications.md
- name: read-a-psa-population-report
  slug: collectors-population-report
  url: https://artifacts.apis.io/collectors/skills/collectors-population-report.md
- name: track-a-psa-grading-order
  slug: collectors-track-order
  url: https://artifacts.apis.io/collectors/skills/collectors-track-order.md
- name: verify-a-psa-certificate
  slug: collectors-verify-certificate
  url: https://artifacts.apis.io/collectors/skills/collectors-verify-certificate.md
slug: collectors
tags:
- Company
- Marketplace
- Collectibles
- Authentication
- Grading
- Trading Cards
- Verification
website: https://www.collectors.com
---
