---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    rate_limit_signal: false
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bekhealth/plans/bekhealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bekhealth-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/bekhealth/security/bekhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bekhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bekhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bekhealth.com/clinical-research-blog/
- group: operate
  title: ''
  type: Support
  url: https://www.bekhealth.com/contact/
- group: operate
  title: ''
  type: Contact
  url: https://www.bekhealth.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bekhealth.com/pricing-roi/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bekhealth.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bekhealth.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://auth.bekhealth.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.bekhealth.com/partners/
- group: other
  title: ''
  type: KnowledgeBase
  url: https://www.bekhealth.com/ehr-library/
- group: company
  title: ''
  type: Press
  url: https://www.bekhealth.com/news/
- group: operate
  title: ''
  type: FAQ
  url: https://www.bekhealth.com/frequently-asked-questions/
- group: other
  title: ''
  type: Marketplace
  url: https://aws.amazon.com/marketplace/pp/prodview-kmhelvjo5koma
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/14836396/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/bekhealth_stock/
- group: agent
  href: https://artifacts.apis.io/bekhealth/llms/bekhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bekhealth-llms.txt
- group: agent
  href: https://artifacts.apis.io/bekhealth/well-known/bekhealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bekhealth-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bekhealth/authentication/bekhealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bekhealth-authentication.yml
- group: other
  href: https://artifacts.apis.io/bekhealth/authentication/bekhealth-authentication.yml
  title: ''
  type: OpenIDConnect
  url: authentication/bekhealth-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bekhealth/scopes/bekhealth-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bekhealth-scopes.yml
- group: design
  href: https://artifacts.apis.io/bekhealth/conformance/bekhealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bekhealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bekhealth/conformance/bekhealth-conformance.yml
  title: ''
  type: Compliance
  url: conformance/bekhealth-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/bekhealth/terms/bekhealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bekhealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bekhealth/privacy/bekhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bekhealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bekhealth/eligibility/bekhealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bekhealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bekhealth/ai-preferences/bekhealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bekhealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bekhealth/data-license/bekhealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bekhealth-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: BEKhealth runs a real documentation portal at docs.bekhealth.com, but every path on it — the root, /openapi.json, /llms.txt, even /.well-known/agent-card.json — returns a 302 into the company's Auth0 tenant at auth.bekhealth.com, so the contract is readable only by an existing customer with a signed BAA/DUA; nothing on the public marketing site names an API at all.
  evidence:
  - status: 302
    url: https://docs.bekhealth.com/
  - status: 302
    url: https://docs.bekhealth.com/openapi.json
  - status: 404
    url: https://api.bekhealth.com/openapi.json
  - status: 404
    url: https://www.bekhealth.com/.well-known/agent-card.json
  - status: 200
    url: https://www.bekhealth.com/llms.txt
  - status: 200
    url: https://auth.bekhealth.com/.well-known/openid-configuration
  reason: customer-only-docs
  state: gated
created: '2026-08-06'
description: BEKhealth is a clinical research technology company whose BEKplatform applies a BERT-based deep-learning model to structured and unstructured electronic health record data — physician notes, pathology reports, clinical endpoints — to power trial feasibility, patient matching and research-grade real-world data for sponsors, CROs and research site networks. The company markets 25+ proprietary EHR adapters reaching roughly 80% of the EHR market (Epic, Cerner, athenahealth, NextGen, eClinicalWorks, Veradigm, Greenway, ModMed, DrChrono, Elation, AdvancedMD, Flatiron, OpenEMR and others), a longitudinal patient graph mapped to an ontology of more than 24 million clinical terms, and the BEKnetwork of 200+ research sites covering 30M+ patient records. Delivery is enterprise SaaS — sold direct and through AWS Marketplace, and embedded in partner platforms such as CRIO eSource/CTMS. BEKhealth operates a documentation portal at docs.bekhealth.com and an Auth0 OpenID Connect issuer at auth.bekhealth.com,
  but publishes no public developer portal, API reference or machine-readable specification; the documented route to the platform is a demo request and a contracted onboarding with BAAs and DUAs.
image: https://www.bekhealth.com/wp-content/uploads/2025/02/BEKhealth_Logo-1.webp
layout: provider
modified: '2026-08-06'
name: BEKHealth
nav: Providers
network: true
overview: 'BEKHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Trials, Clinical Research, and Electronic Health Records.


  BEKHealth''s developer surface includes engineering blog, support, pricing, FAQ, authentication, and 24 more developer resources.'
plans:
- name: BEKHealth Plans Pricing
  plan_count: 0
  slug: bekhealth-plans-pricing
random_paper: 16
scopes:
- name: BEKHealth Scopes
  scope_count: 14
  slug: bekhealth-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.16
      facet: regulatory
      mean: 12.1
      score: 26.5
      weight: 0.15
    base: 23.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 25.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bekhealth/bekhealth-2026-08-07T162257.png
security:
- kind: authentication
  name: BEKHealth Authentication
  slug: bekhealth-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BEKHealth Domain Security
  slug: bekhealth-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: bekhealth
tags:
- Company
- Healthcare
- Clinical Trials
- Clinical Research
- Electronic Health Records
- Real-World Data
- Artificial Intelligence
- Patient Recruitment
- Life Sciences
- Health Data
website: https://www.bekhealth.com/
---
