---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 2 published API entries'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Partner-facing integration APIs for EHRs, telehealth platforms and healthcare applications, covering medical encounter transcription, clinical note generation, integrated CDI with ICD-10 suggestions, '
  name: Ambience Integration API
  slug: ambience-integration-api
- description: The OpenID Connect provider fronting the Ambience application and API platform. Publishes an RFC 8414 / OIDC Discovery document anonymously at /.well-known/openid-configuration, advertising authorizat
  name: Ambience Identity (OAuth 2.0 / OpenID Connect)
  slug: ambience-identity-oauth-20-openid-connect
artifact_total: 6
common:
- group: build
  title: ''
  type: Clinicians
  url: https://www.ambiencehealthcare.com/clinicians
- group: other
  title: ''
  type: Business
  url: https://www.ambiencehealthcare.com/business
- group: other
  title: ''
  type: Informatics
  url: https://www.ambiencehealthcare.com/informatics
- group: start
  title: ''
  type: Demo
  url: https://www.ambiencehealthcare.com/demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ambience-healthcare
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AmbienceHQ
- group: auth
  href: https://artifacts.apis.io/ambience-healthcare/authentication/ambience-healthcare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ambience-healthcare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ambience-healthcare/scopes/ambience-healthcare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ambience-healthcare-scopes.yml
- group: agent
  href: https://artifacts.apis.io/ambience-healthcare/well-known/ambience-healthcare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ambience-healthcare-well-known.yml
- group: design
  href: https://artifacts.apis.io/ambience-healthcare/conformance/ambience-healthcare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ambience-healthcare-conformance.yml
- group: build
  href: https://artifacts.apis.io/ambience-healthcare/packages/ambience-healthcare-packages.yml
  title: ''
  type: Packages
  url: packages/ambience-healthcare-packages.yml
- group: agent
  href: https://artifacts.apis.io/ambience-healthcare/llms/ambience-healthcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ambience-healthcare-llms.txt
- group: auth
  href: https://artifacts.apis.io/ambience-healthcare/security/ambience-healthcare-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ambience-healthcare-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ambience-healthcare/security/ambience-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambience-healthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ambiencehealthcare.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ambiencehealthcare.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ambiencehealthcare.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ambiencehealthcare.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ambience-Healthcare
- group: start
  title: ''
  type: SignUp
  url: https://www.ambiencehealthcare.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.ambiencehealthcare.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ambiencehealthcare.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/65be6ed75db0972f744bb6b1/65c1a3f7d8cbb7b2397bd541_63fd4608cf1aa8041a98d378_terms.pdf
- group: auth
  title: ''
  type: Compliance
  url: https://www.ambiencehealthcare.com/informatics
- group: company
  title: ''
  type: Careers
  url: https://www.ambiencehealthcare.com/careers
- group: other
  title: ''
  type: CustomerStories
  url: https://www.ambiencehealthcare.com/customer-stories
- group: other
  title: ''
  type: Products
  url: https://www.ambiencehealthcare.com/products
- group: commercial
  href: https://artifacts.apis.io/ambience-healthcare/terms/ambience-healthcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ambience-healthcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ambience-healthcare/privacy/ambience-healthcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ambience-healthcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ambience-healthcare/compliance/ambience-healthcare-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ambience-healthcare-compliance.yml
- group: other
  href: https://artifacts.apis.io/ambience-healthcare/eligibility/ambience-healthcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ambience-healthcare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ambience-healthcare/ai-preferences/ambience-healthcare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ambience-healthcare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ambience-healthcare/data-license/ambience-healthcare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ambience-healthcare-data-license.yml
created: '2026-07-31'
description: 'Ambience Healthcare is a San Francisco based ambient clinical AI company whose platform listens to the patient encounter and produces documentation, coding and revenue-cycle output for health systems. Its products include AutoScribe (ambient AI medical scribe tuned to 100+ specialties and subspecialties), AutoCDI, AutoAVS, AutoRefer, AutoPrep, a Chart Awareness layer and a nursing suite. Ambience runs inside the EHR rather than beside it: it is distributed through the Epic Toolbox (Hyperspace and Haiku) using SMART on FHIR, through the athenahealth Marketplace, and into Oracle Cerner Millennium over FHIR and REST APIs, reading patient context from the chart and writing structured notes, codes and summaries back. The company also publishes a partner-facing Integration API programme at docs.ambiencehealthcare.com for EHRs, telehealth platforms and healthcare applications covering encounter transcription, note generation, CDI with ICD-10 suggestion and chart context enrichment,
  with access granted on request rather than through public self-service signup.'
image: https://framerusercontent.com/images/l2jbzG0Wzk7GJYt31m2QzU82JzQ.png
layout: provider
modified: '2026-07-31'
name: Ambience Healthcare
nav: Providers
network: true
overview: 'Ambience Healthcare is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Clinical Documentation, and Ambient AI.


  Ambience Healthcare''s developer surface includes authentication, documentation, engineering blog, signup flow, and 29 more developer resources.'
random_paper: 26
scopes:
- name: Ambience Healthcare Scopes
  scope_count: 14
  slug: ambience-healthcare-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 12.1
      score: 31.3
      weight: 0.15
    base: 27.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.56
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 30.6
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
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ambience-healthcare/ambience-healthcare-2026-08-07T161310.png
security:
- kind: authentication
  name: Ambience Healthcare Authentication
  slug: ambience-healthcare-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Ambience Healthcare Domain Security
  slug: ambience-healthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Ambience Healthcare Trust Center
  slug: ambience-healthcare-trust-center
  summary_line: HIPAA
slug: ambience-healthcare
tags:
- Company
- Healthcare
- Artificial Intelligence
- Clinical Documentation
- Ambient AI
- Medical Coding
- Electronic Health Records
- FHIR
- Health IT
- Speech Recognition
website: https://www.ambiencehealthcare.com/
---
