---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/vumedi/security/vumedi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vumedi-domain-security.yml
- group: design
  href: https://artifacts.apis.io/vumedi/conformance/vumedi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vumedi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vumedi/llms/vumedi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vumedi-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.vumedi.com/
- group: company
  title: ''
  type: About
  url: https://www.vumedi.com/public/pages/about/
- group: start
  title: ''
  type: SignUp
  url: https://www.vumedi.com/accounts/register/
- group: start
  title: ''
  type: Login
  url: https://www.vumedi.com/accounts/login/
- group: operate
  title: ''
  type: Support
  url: https://www.vumedi.com/public/pages/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.vumedi.com/public/pages/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vumedi.com/public/pages/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vumedi.com/public/pages/privacy/
- group: company
  title: ''
  type: Partners
  url: https://www.vumedi.com/public/pages/partnering/
- group: company
  title: ''
  type: Careers
  url: https://www.vumedi.com/public/pages/jobs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VuMedi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vumedi-inc
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/vumedi
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/vumedi/id1074275721
- group: other
  title: ''
  type: StockProfile
  url: https://forgeglobal.com/vumedi_stock/
- group: commercial
  href: https://artifacts.apis.io/vumedi/terms/vumedi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vumedi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vumedi/privacy/vumedi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vumedi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vumedi/eligibility/vumedi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vumedi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vumedi/ai-preferences/vumedi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vumedi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vumedi/data-license/vumedi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vumedi-data-license.yml
created: '2026-08-02'
description: VuMedi (Vumedi, Inc.) operates a video education platform for physicians and other healthcare professionals. Founded in 2008 and headquartered in Oakland, California, with offices in Saint Louis Park, Minnesota and Zagreb, Croatia, the platform aggregates a library of long-form educational videos, webinars, conference coverage and case discussions contributed by key opinion leaders and academic medical centers across more than twenty-five clinical specialties. Physicians use it to watch surgical technique videos, follow live and on-demand webinars, discuss cases with peers and presenters, and stay current on clinical evidence. The company monetizes through industry partnerships with pharmaceutical and medical-device brands rather than a subscription paywall. As of August 2026 VuMedi publishes no public developer program, API documentation, machine-readable API contract, SDKs or MCP server; its public surface is the consumer web application, an iOS app, and a set of static marketing
  and policy pages.
image: https://static.vumedi.com/gfx/favicons/android-icon-192x192.png
layout: provider
modified: '2026-08-02'
name: VuMedi
nav: Providers
network: true
overview: 'VuMedi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Education, Continuing Medical Education, and Video.


  VuMedi''s developer surface includes signup flow, support, FAQ, and 20 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 17.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vumedi/vumedi-2026-09-02T170332.png
security:
- kind: domain-security
  name: VuMedi Domain Security
  slug: vumedi-domain-security
  summary_line: TLSv1.2 · DMARC
slug: vumedi
tags:
- Company
- Healthcare
- Medical Education
- Continuing Medical Education
- Video
- Physicians
- Life Sciences
- Content Platform
website: https://www.vumedi.com/
---
