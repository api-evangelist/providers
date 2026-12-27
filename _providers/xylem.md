---
access_model:
  confidence: medium
  label: Quote-only, no public plans or self-serve signup
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.xylem.com/en-us/products--services/software/
  - plans/xylem-plans-pricing.yml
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Xylem Agentic Access
  operation_count: 57
  slug: xylem-agentic-access
  summary_line: 57 operations · 20 acting
api_count: 1
apis:
- baseURL: https://apis-dev.xylem.com
  baseurl_source: declared
  description: The DocView API from Xylem — 7 operation(s) for docview.
  name: Xylem Doc View API
  slug: xylem-docview-api
- baseURL: https://apis-dev.xylem.com
  baseurl_source: declared
  description: The Infor API from Xylem — 1 operation(s) for infor.
  name: Xylem Infor API
  slug: xylem-infor-api
- baseURL: https://apis-dev.xylem.com
  baseurl_source: declared
  description: The MES API from Xylem — 16 operation(s) for mes.
  name: Xylem MES API
  slug: xylem-mes-api
- baseURL: https://apis-dev.xylem.com
  baseurl_source: declared
  description: The MES_v2 API from Xylem — 21 operation(s) for mes_v2.
  name: Xylem MES V2 API
  slug: xylem-mes-v2-api
- baseURL: https://apis-dev.xylem.com
  baseurl_source: declared
  description: The NamePlate API from Xylem — 9 operation(s) for nameplate.
  name: Xylem Name Plate API
  slug: xylem-nameplate-api
- baseURL: https://apis-dev.xylem.com
  baseurl_source: declared
  description: The SerialCard API from Xylem — 3 operation(s) for serialcard.
  name: Xylem Serial Card API
  slug: xylem-serialcard-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/xylem/capabilities/xylem-capability-edges.yml
  title: Xylem Business Capability Map
  type: CapabilityMap
  url: capabilities/xylem-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xylem/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/xylem/agentic-access/xylem-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xylem-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/xylem/rules/xylem-rules.yml
  title: ''
  type: Spectral
  url: rules/xylem-rules.yml
- group: design
  href: https://artifacts.apis.io/xylem/vocabulary/xylem-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xylem-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xylem/data-model/xylem-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xylem-data-model.yml
- group: operate
  href: https://artifacts.apis.io/xylem/lifecycle/xylem-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/xylem-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/xylem/hosts/xylem-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xylem-hosts.yml
- group: other
  href: https://artifacts.apis.io/xylem/vendors/xylem-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xylem-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.xylem.com/en-us/about-xylem/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.xylem.com/en-us/about-xylem/leadership/
- group: company
  title: ''
  type: Website
  url: https://www.xylem.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xylem-inc
- group: company
  title: ''
  type: Blog
  url: https://www.xylem.com/en-us/resources/blogs/making-waves/
- group: operate
  title: ''
  type: Support
  url: https://www.xylem.com/en-us/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xylem.com/en-us/support/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xylem.com/en-us/resources/policies/privacy/
- group: start
  title: ''
  type: Login
  url: https://cloud.xylem.com/xcloud/sso/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xylem.com/
- group: auth
  href: https://artifacts.apis.io/xylem/security/xylem-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/xylem-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xylem/security/xylem-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xylem-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xylem/security/xylem-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xylem-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xylem/security/xylem-trust-center.yml
  title: ''
  type: Compliance
  url: security/xylem-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xylem/security/xylem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xylem-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/xylem/well-known/xylem-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xylem-well-known.yml
- group: auth
  href: https://artifacts.apis.io/xylem/authentication/xylem-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xylem-authentication.yml
- group: design
  href: https://artifacts.apis.io/xylem/conformance/xylem-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xylem-conformance.yml
- group: design
  href: https://artifacts.apis.io/xylem/conventions/xylem-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xylem-conventions.yml
- group: design
  href: https://artifacts.apis.io/xylem/errors/xylem-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xylem-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xylem/lifecycle/xylem-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xylem-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/xylem/plans/xylem-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xylem-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xylem/rate-limits/xylem-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xylem-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xylem/terms/xylem-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xylem-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xylem/privacy/xylem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xylem-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xylem/eligibility/xylem-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xylem-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/xylem/data-license/xylem-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xylem-data-license.yml
created: '2026-03-21'
description: 'Xylem Inc. (NYSE: XYL) is a global water technology company that moves, treats, analyzes, monitors and returns water to the environment across the full water cycle. Its brands include Sensus smart metering and AMI networks, Xylem Vue utility operations software built with Idrica''s GoAigua platform, YSI water quality instrumentation, HYPACK hydrographic survey software, and the Flygt, Godwin, WEDECO and Aanderaa product lines. Xylem operates live, first-party API hosts for Xylem Cloud, the Xylem Vue services and its product selector, but publishes no API contract, developer portal or reference for any of them; the one machine-readable document it serves anonymously is the OpenID Connect discovery metadata for the Xylem Cloud identity realm.'
finops:
- has_sources: true
  method: derived
  name: Xylem Finops
  primary_unit: ''
  service_category: ''
  slug: xylem-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xylem.png
layout: provider
modified: '2026-09-04'
name: Xylem
nav: Providers
network: true
overview: 'Xylem publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Doc View API, Infor API, MES API, and 3 more. Tagged areas include Fortune 1000, Water, Water Technology, Utilities, and Smart Metering.


  The Xylem catalog on APIs.io includes 1 Spectral governance ruleset.


  Xylem''s developer surface includes engineering blog, support, authentication, and 33 more developer resources.'
plans:
- name: Xylem Plans Pricing
  plan_count: 0
  slug: xylem-plans-pricing
press:
- date: ''
  title: 'Reimagining Water Management: Generative AI as a ...'
  url: https://www.bluefieldresearch.com/research/reimagining-water-management-generative-ai-as-a-strategic-utility-asset/
- date: ''
  title: By 2050, AI could add 30 trillion liters of water demand ...
  url: https://www.facebook.com/XylemIncorporated/posts/by-2050-ai-could-add-30-trillion-liters-of-water-demand-each-year-that-scale-car/1289921993170804/
- date: ''
  title: Press Releases | Investor Relations - SEC Filings | Xylem
  url: https://xyleminc.gcs-web.com/news-events/news-releases
- date: ''
  title: AI's Water Demand to Surge Nearly 130% by 2050
  url: https://www.xylem.com/en-il/about-xylem/newsroom/press-releases/ais-water-demand-to-surge-nearly-130-by-2050--new-research-shows-how-to-build-a-water-secure-ai-economy/
- date: ''
  title: '99.1'
  url: https://www.sec.gov/Archives/edgar/data/1524472/000152447226000065/xyl04282026ex991.htm
random_paper: 39
rate_limits:
- limit_count: 0
  name: Xylem Rate Limits
  slug: xylem-rate-limits
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Xylem API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: xylem-rules
scopes:
- name: Xylem Scopes
  scope_count: 0
  slug: xylem-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 13.2
      score: 38.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.0
  coverage:
    artifact_dirs: 38
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 44.1
    developer_ergonomics: 29.7
    discoverability: 69.6
    operational_transparency: 31.0
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xylem/xylem-2026-06-20T201717.png
security:
- kind: authentication
  name: Xylem Authentication
  slug: xylem-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Xylem Domain Security
  slug: xylem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Xylem Vulnerability Disclosure
  slug: xylem-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Xylem Trust Center
  slug: xylem-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: xylem-mes-order-lookup
  slug: xylem-mes-order-lookup
  url: https://artifacts.apis.io/xylem/skills/xylem-mes-order-lookup.md
slug: xylem
tags:
- Fortune 1000
- Water
- Water Technology
- Utilities
- Smart Metering
- Industrial IoT
- Water Quality
- Wastewater
- Manufacturing
website: https://www.xylem.com
---
