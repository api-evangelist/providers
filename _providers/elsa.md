---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ELSA Agentic Access
  operation_count: 2
  slug: elsa-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.elsanow.io/api/v2
  baseurl_source: declared
  description: The Scripted API from ELSA — 1 operation(s) for scripted.
  name: ELSA Scripted API
  slug: elsa-scripted-api
- baseURL: https://api.elsanow.io/api/v2
  baseurl_source: declared
  description: The Unscripted API from ELSA — 1 operation(s) for unscripted.
  name: ELSA Unscripted API
  slug: elsa-unscripted-api
artifact_total: 13
collections:
- collection_type: open
  name: ELSA Speech Assessment Scripted API
  slug: open-elsa-scripted-api
- collection_type: open
  name: ELSA Speech Assessment Scripted Unscripted API
  slug: open-elsa-unscripted-api
- collection_type: open
  name: ELSA Speech Assessment API
  slug: open-elsa
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://help.elsaspeak.com/en/collections/1467874-getting-started
- group: design
  href: https://artifacts.apis.io/elsa/rules/elsa-rules.yml
  title: ''
  type: Spectral
  url: rules/elsa-rules.yml
- group: design
  href: https://artifacts.apis.io/elsa/vocabulary/elsa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elsa-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/elsa/security/elsa-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/elsa-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/elsa/conformance/elsa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elsa-conformance.yml
- group: auth
  href: https://artifacts.apis.io/elsa/well-known/elsa-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elsa-help-security.txt
- group: auth
  href: https://artifacts.apis.io/elsa/well-known/elsa-business-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elsa-business-help-security.txt
- group: agent
  href: https://artifacts.apis.io/elsa/well-known/elsa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elsa-well-known.yml
- group: other
  href: https://artifacts.apis.io/elsa/hosts/elsa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elsa-hosts.yml
- group: build
  href: https://artifacts.apis.io/elsa/integrations/elsa-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/elsa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/elsa/vendors/elsa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elsa-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.elsaspeak.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elsaspeak.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.elsaspeak.com/vi/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.elsaspeak.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elsaspeak.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.elsaspeak.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://elsaspeak.com/en/enterprise/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.elsaspeak.com/en/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.elsaspeak.com/en/feed/
- group: agent
  href: https://artifacts.apis.io/elsa/agentic-access/elsa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elsa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/elsa/security/elsa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elsa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elsa/security/elsa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elsa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/elsa/authentication/elsa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elsa-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elsa
- group: company
  title: ''
  type: Website
  url: https://www.elsaspeak.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-external-doc.elsanow.co/
- group: commercial
  href: https://artifacts.apis.io/elsa/plans/elsa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elsa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elsa/rate-limits/elsa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elsa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/elsa/finops/elsa-finops.yml
  title: ''
  type: FinOps
  url: finops/elsa-finops.yml
coverage:
  checked: '2026-12-08'
  detail: Documentation is served via Docusaurus and contains no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://api-external-doc.elsanow.co/
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-21'
description: ELSA (English Language Speech Assistant) builds AI speech-recognition and pronunciation-assessment technology for non-native English speakers, powering the ELSA Speak consumer app. The ELSA API is a partner/B2B speech-assessment service that scores recorded or streamed English audio across pronunciation, fluency, intonation, grammar, and vocabulary, returning sentence, word, and phoneme-level feedback.
finops:
- has_sources: true
  method: generated
  name: ELSA Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: elsa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elsa.png
layout: provider
modified: '2026-10-06'
name: ELSA
nav: Providers
network: true
overview: 'ELSA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Scripted API and Unscripted API. Tagged areas include Speech Assessment, Pronunciation, Speech Recognition, Language Learning, and Artificial Intelligence.


  The ELSA catalog on APIs.io includes 1 Spectral governance ruleset.


  ELSA''s developer surface includes getting-started guide, support, pricing, engineering blog, authentication, documentation, and 24 more developer resources.'
plans:
- name: ELSA Plans Pricing
  plan_count: 3
  slug: elsa-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: ELSA Rate Limits
  slug: elsa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ELSA API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: elsa-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.45
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 55.8
    discoverability: 76.8
    operational_transparency: 35.7
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/elsa/elsa-2026-07-25T213209.png
security:
- kind: authentication
  name: ELSA Authentication
  slug: elsa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ELSA Domain Security
  slug: elsa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ELSA Vulnerability Disclosure
  slug: elsa-vulnerability-disclosure
  summary_line: no policy recorded
slug: elsa
tags:
- Speech Assessment
- Pronunciation
- Speech Recognition
- Language Learning
- Artificial Intelligence
website: https://www.elsaspeak.com
---
