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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Emerson Electric Agentic Access
  operation_count: 1
  slug: emerson-electric-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://apim.gateway.emerson.com/api/device/v1
  baseurl_source: declared
  description: The Device Summary API from Emerson Electric — 1 operation(s) for device summary.
  name: Emerson Electric Device Summary API
  slug: emerson-electric-device-summary-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/emerson-electric/agentic-access/emerson-electric-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emerson-electric-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/emerson-electric/rules/emerson-electric-rules.yml
  title: ''
  type: Spectral
  url: rules/emerson-electric-rules.yml
- group: design
  href: https://artifacts.apis.io/emerson-electric/json-ld/emerson-electric-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emerson-electric-context.jsonld
- group: design
  href: https://artifacts.apis.io/emerson-electric/vocabulary/emerson-electric-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emerson-electric-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/emerson-electric/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emerson-electric/data-model/emerson-electric-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emerson-electric-data-model.yml
- group: design
  href: https://artifacts.apis.io/emerson-electric/conventions/emerson-electric-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emerson-electric-conventions.yml
- group: design
  href: https://artifacts.apis.io/emerson-electric/errors/emerson-electric-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emerson-electric-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emerson-electric/conformance/emerson-electric-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emerson-electric-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emerson-electric/well-known/emerson-electric-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emerson-electric-well-known.yml
- group: other
  href: https://artifacts.apis.io/emerson-electric/hosts/emerson-electric-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emerson-electric-hosts.yml
- group: build
  href: https://artifacts.apis.io/emerson-electric/integrations/emerson-electric-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/emerson-electric-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/emerson-electric/vendors/emerson-electric-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emerson-electric-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.emerson.com/en/corporate/trust-center
- group: other
  title: ''
  type: Leadership
  url: https://www.emerson.com/en/corporate/leadership
- group: auth
  href: https://artifacts.apis.io/emerson-electric/authentication/emerson-electric-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emerson-electric-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.emerson.com/en/corporate/insights
- group: auth
  href: https://artifacts.apis.io/emerson-electric/security/emerson-electric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emerson-electric-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EmersonElectricCo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emerson
- group: company
  title: Website
  type: Website
  url: https://www.emerson.com/
- group: company
  title: About Emerson
  type: About
  url: https://www.emerson.com/en-us/about-us
- group: company
  title: Investor Relations
  type: InvestorRelations
  url: https://www.emerson.com/en-us/investors
- group: company
  title: Newsroom
  type: News
  url: https://www.emerson.com/en-us/news
- group: company
  title: Careers
  type: Careers
  url: https://www.emerson.com/en-us/careers
- group: other
  title: Software Downloads
  type: Downloads
  url: https://mysoftware.emerson.com/
- group: learn
  title: Training
  type: Training
  url: https://mytraining.emerson.com/
- group: operate
  title: Contact
  type: ContactUs
  url: https://www.emerson.com/en-us/contact-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.emerson.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.emerson.com/apis
- group: start
  title: ''
  type: SignUp
  url: https://developer.emerson.com/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emerson.com/en/corporate/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emerson.com/en/corporate/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/emerson-electric/terms/emerson-electric-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emerson-electric-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emerson-electric/privacy/emerson-electric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emerson-electric-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emerson-electric/compliance/emerson-electric-compliance.yml
  title: ''
  type: Attestations
  url: compliance/emerson-electric-compliance.yml
- group: other
  href: https://artifacts.apis.io/emerson-electric/eligibility/emerson-electric-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emerson-electric-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/emerson-electric/ai-preferences/emerson-electric-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/emerson-electric-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/emerson-electric/data-license/emerson-electric-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emerson-electric-data-license.yml
created: '2026-03-21'
description: Emerson Electric is a Fortune 500 global automation leader with more than 135 years of innovation history. Its portfolio spans automation systems, discrete automation, final control, measurement instrumentation, and test and measurement, marketed through brands such as Fisher, Rosemount, DeltaV, Micro Motion, ASCO, Bettis, PACSystems, Flexim, and NI. Emerson serves industries including power, oil and gas, chemical, life sciences, food and beverage, automotive, data centers, mining, and marine. This repository captures the public APIs, developer resources, and machine-readable artifacts associated with Emerson Electric.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emerson-electric.png
json_schemas:
- name: inline_response_204
  property_count: 1
  slug: emerson-electric-inline-response-204
- name: SerialNumber
  property_count: 8
  slug: emerson-electric-serial-number
jsonld:
- class_count: 8
  name: Emerson Electric Context
  property_count: 15
  slug: emerson-electric-context
layout: provider
modified: '2026-10-20'
name: Emerson Electric
nav: Providers
network: true
overview: 'Emerson Electric publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Device Summary API. Tagged areas include Fortune 500, Automation, Industrial, Process Control, and Measurement Instrumentation.


  The Emerson Electric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Emerson Electric''s developer surface includes authentication, engineering blog, product news, training material, API reference, signup flow, and 33 more developer resources.'
plans:
- name: Emerson Electric Plans Pricing
  plan_count: 0
  slug: emerson-electric-plans-pricing
press:
- date: ''
  title: How AI is Powering the Future of Industrial Automation - All ...
  url: https://videos.emerson.com/detail/videos/all-videos/video/6374057539112/how-ai-is-powering-the-future-of-industrial-automation?autoStart=true
- date: ''
  title: Newsroom
  url: https://www.emerson.com/en/corporate/news
- date: ''
  title: Is Emerson Electric's (EMR) New AI Advisor Transforming ...
  url: https://finance.yahoo.com/news/emerson-electrics-emr-ai-advisor-125844141.html
- date: ''
  title: Emerson's Expanded AI Portfolio Paves the Way for More ...
  url: https://www.emerson.com/en/corporate/news/2025/05-emerson-expanded-ai-portfolio-paves-the-way-for-more-optimized-autonomous-operations
- date: ''
  title: 'Data & Digital: TotalEnergies and Emerson Sign a Strategic ...'
  url: https://www.publicnow.com/view/BC7A0BB26337D17A0F96D3435D846FDBEAE3554A
random_paper: 9
rate_limits:
- limit_count: 0
  name: Emerson Electric Rate Limits
  slug: emerson-electric-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Emerson Electric API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: emerson-electric-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 46.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.39
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 41.3
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/emerson-electric/emerson-electric-2026-06-20T180635.png
security:
- kind: authentication
  name: Emerson Electric Authentication
  slug: emerson-electric-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Emerson Electric Domain Security
  slug: emerson-electric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: lookup-device-by-serial-number
  slug: emerson-electric-lookup-device-by-serial-number
  url: https://artifacts.apis.io/emerson-electric/skills/emerson-electric-lookup-device-by-serial-number.md
slug: emerson-electric
tags:
- Fortune 500
- Automation
- Industrial
- Process Control
- Measurement Instrumentation
- Devices
website: https://www.emerson.com/
---
