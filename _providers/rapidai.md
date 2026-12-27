---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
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
api_count: 1
apis:
- description: The commercial API behind the Rapid Technology Partner Program, which lets technology partners integrate Rapid imaging results into their own products and services. Access is granted through the partn
  name: Rapid Technology Partner API
  slug: rapid-platform-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.rapidai.com/
- group: operate
  title: ''
  type: Support
  url: https://www.rapidai.com/customer-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.rapidai.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.rapidai.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.rapidai.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ischemaview
- group: start
  title: ''
  type: Login
  url: https://app.rapidai.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rapidai.com/privacy-policy
- group: operate
  title: ''
  type: ContactUs
  url: https://www.rapidai.com/contact-us
- group: company
  title: ''
  type: Press
  url: https://www.rapidai.com/news-and-press
- group: company
  title: ''
  type: Careers
  url: https://www.rapidai.com/careers
- group: company
  title: ''
  type: About
  url: https://www.rapidai.com/about-us
- group: other
  title: ''
  type: Education
  url: https://u.rapid.ai/
- group: company
  title: ''
  type: Partners
  url: https://www.rapidai.com/partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rapid-ai/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/rapidai_stock/
- group: auth
  href: https://artifacts.apis.io/rapidai/authentication/rapidai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rapidai-authentication.yml
- group: design
  href: https://artifacts.apis.io/rapidai/lifecycle/rapidai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rapidai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rapidai/conformance/rapidai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rapidai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.rapidai.com/it
- group: auth
  href: https://artifacts.apis.io/rapidai/security/rapidai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rapidai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rapidai/security/rapidai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapidai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rapidai/llms/rapidai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rapidai-llms.txt
- group: other
  href: https://artifacts.apis.io/rapidai/privacy/rapidai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rapidai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rapidai/compliance/rapidai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rapidai-compliance.yml
created: '2026-08-02'
description: RapidAI (legal entity iSchemaView, Inc., San Mateo, California) builds a deep clinical AI platform for medical imaging, best known for the Rapid product family used in stroke and vascular care. Founded in 2012 by Stanford researchers Roland Bammer and Gregory Albers, its FDA-cleared modules — Rapid ASPECTS, Rapid CTA, Rapid CTP, Rapid LVO, Rapid ICH, Rapid MRI, Rapid PE, Rapid Aortic, Rapid Aneurysm and Lumina 3D — analyze non-contrast CT, CT angiography, CT perfusion and MRI studies to triage ischemic stroke, hemorrhagic stroke, aneurysm, pulmonary embolism and aortic disease. The Rapid Enterprise Platform runs on-premise, in the cloud, or on Rapid Edge Cloud, and integrates with hospital PACS, RIS, EHR and radiology worklist systems through standard HL7, FHIR and DICOM interfaces plus custom APIs. RapidAI runs a Rapid Technology Partner Program with an API that lets technology partners integrate Rapid results into their own products; that API is commercial and gated — there
  is no public developer portal, OpenAPI definition, or self-service sign-up.
image: https://www.rapidai.com/hubfs/RapidAILogo_New.png
layout: provider
modified: '2026-08-02'
name: RapidAI
nav: Providers
network: true
overview: 'RapidAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Medical Imaging, Artificial Intelligence, Radiology, and Clinical Decision Support.


  RapidAI''s developer surface includes support, engineering blog, authentication, and 22 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 12.1
      score: 20.6
      weight: 0.15
    base: 22.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.38
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 23.4
  provenance:
    conformance: first-party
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
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rapidai/rapidai-2026-09-02T152850.png
security:
- kind: authentication
  name: RapidAI Authentication
  slug: rapidai-authentication
  summary_line: unknown-api-token/saml-sso · 3 schemes
- kind: domain-security
  name: RapidAI Domain Security
  slug: rapidai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: RapidAI Trust Center
  slug: rapidai-trust-center
  summary_line: HIPAA, GDPR, ISO 13485, ISO 27001, ISO 27701, ISO 42001, SOC 2 Type 2, CSA STAR
slug: rapidai
tags:
- Healthcare
- Medical Imaging
- Artificial Intelligence
- Radiology
- Clinical Decision Support
- Stroke
- DICOM
- HL7
- FHIR
- Diagnostics
website: https://www.rapidai.com/
---
