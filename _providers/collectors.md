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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-11-28'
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
artifact_total: 9
collections:
- collection_type: open
  name: PSA Public PSA Public API Methods API
  slug: open-collectors-psa-public-api-methods-api
common:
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
created: '2026-07-17'
description: Collectors (Collectors Holdings, Inc.) is the parent company behind PSA, PCGS, Beckett, SGC, Card Ladder, and Collectors vault and financial services — the infrastructure powering trust, authentication, grading, vaulting, and marketplace services for trading cards, coins, currency, and memorabilia. Its PSA brand publishes a public developer API for certificate verification, grading order and submission tracking, and population reports, secured with Bearer access tokens.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/collectors.png
layout: provider
modified: '2026-10-06'
name: Collectors
nav: Providers
network: true
overview: 'Collectors publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: PSA Public API Methods API. Tagged areas include Company, Marketplace, Collectibles, Authentication, and Grading.


  The Collectors catalog on APIs.io includes 1 Spectral governance ruleset.


  Collectors'' developer surface includes documentation, API reference, signup flow, engineering blog, authentication, and 21 more developer resources.'
random_paper: 16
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
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    base: 38.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.78
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 42.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 37.8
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
skill_count: 3
skills:
- name: Read a PSA population report
  slug: collectors-population-report
- name: Track a PSA grading order
  slug: collectors-track-order
- name: Verify a PSA certificate
  slug: collectors-verify-certificate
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
