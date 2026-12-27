---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://gammatile.com/patient-resource-center/news/
- group: auth
  href: https://artifacts.apis.io/gt-medical-technologies/security/gt-medical-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gt-medical-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gammatile.com/
- group: company
  title: ''
  type: About
  url: https://gammatile.com/about-gt-medical-technologies/
- group: other
  title: ''
  type: Product
  url: https://gammatile.com/gammatile/about/
- group: other
  title: ''
  type: HowItWorks
  url: https://gammatile.com/gammatile/how-it-works/
- group: operate
  title: ''
  type: Contact
  url: https://gammatile.com/contact/
- group: operate
  title: ''
  type: Support
  url: https://gammatile.com/hcp/contact/
- group: company
  title: ''
  type: News
  url: https://gammatile.com/hcp/resource-center/news/
- group: other
  title: ''
  type: Research
  url: https://gammatile.com/hcp/resource-center/publications/
- group: start
  title: ''
  type: Login
  url: https://orders.gammatile.com/orders/s/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gammatile.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gammatile.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gt-medical-technologies-inc
- group: agent
  href: https://artifacts.apis.io/gt-medical-technologies/well-known/gt-medical-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gt-medical-technologies-well-known.yml
- group: agent
  href: https://artifacts.apis.io/gt-medical-technologies/llms/gt-medical-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gt-medical-technologies-llms.txt
- group: build
  href: https://artifacts.apis.io/gt-medical-technologies/packages/gt-medical-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/gt-medical-technologies-packages.yml
- group: commercial
  href: https://artifacts.apis.io/gt-medical-technologies/plans/gt-medical-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gt-medical-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gt-medical-technologies/rate-limits/gt-medical-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gt-medical-technologies-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gt-medical-technologies/conformance/gt-medical-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gt-medical-technologies-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/gt-medical-technologies/terms/gt-medical-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gt-medical-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gt-medical-technologies/privacy/gt-medical-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gt-medical-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gt-medical-technologies/eligibility/gt-medical-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gt-medical-technologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gt-medical-technologies/data-license/gt-medical-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gt-medical-technologies-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: GT Medical Technologies manufactures GammaTile, a physical Cesium-131 collagen implant placed during brain surgery, and its entire web estate is a 44-page Next.js marketing and clinical site for patients and neurosurgeons; the only application it runs is a Salesforce Experience Cloud ordering portal at orders.gammatile.com whose stock platform OIDC discovery document is the sole machine-readable file anywhere on a company-controlled host, while every OpenAPI, GraphQL, MCP, agent-card and llms.txt path on gammatile.com returns a hard 404 and the legacy gtmedtech.com domain answers HTTP 200 with an identical 104899-byte copy of the homepage for every path including a nonsense control, making it a soft-404 catch-all rather than a developer surface.
  evidence:
  - status: 404
    url: https://gammatile.com/openapi.json
  - status: 404
    url: https://gammatile.com/llms.txt
  - status: 404
    url: https://gammatile.com/.well-known/agent-card.json
  - status: 404
    url: https://gammatile.com/.well-known/security.txt
  - status: 200
    url: https://orders.gammatile.com/orders/.well-known/openid-configuration
  - status: 200
    url: https://gtmedtech.com/nonexistent-control-98765
  - status: 404
    url: https://api.github.com/orgs/gtmedtech
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: GT Medical Technologies, Inc. is a Tempe, Arizona medical device company founded by brain tumor specialists to commercialize GammaTile, an FDA-cleared, bioabsorbable collagen implant embedded with Cesium-131 radiation seeds. Surgeons place the tiles directly into the resection cavity at the time of brain tumor removal, delivering immediate, targeted radiation without the weeks-long healing delay conventional external beam radiotherapy requires. The company sells a physical, prescription-only implant to hospitals and neurosurgical centers through a direct sales force and a Salesforce-based ordering portal; it publishes no public API, SDK, developer portal, or machine-readable specification of any kind.
image: https://gammatile.com/opengraph-image-1imx6w.png?opengraph-image.15hodd663qzs1.png
layout: provider
modified: '2026-10-06'
name: GT Medical Technologies
nav: Providers
network: true
overview: 'GT Medical Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Oncology, and Radiation Oncology.


  GT Medical Technologies'' developer surface includes engineering blog, support, product news, and 21 more developer resources.'
plans:
- name: GT Medical Technologies Plans Pricing
  plan_count: 0
  slug: gt-medical-technologies-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: GT Medical Technologies Rate Limits
  slug: gt-medical-technologies-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    base: 16.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 17.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gt-medical-technologies/gt-medical-technologies-2026-09-02T145642.png
security:
- kind: domain-security
  name: GT Medical Technologies Domain Security
  slug: gt-medical-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gt-medical-technologies
tags:
- Company
- Medical Devices
- Healthcare
- Oncology
- Radiation Oncology
- Brachytherapy
- Neurosurgery
- Brain Tumors
- Medical Technology
- Arizona
website: https://gammatile.com/
---
