---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://help.animahealth.com/en/articles/14655202-ingestion-mesh-integration-setup-emis-practices
- group: docs
  title: ''
  type: Documentation
  url: https://help.animahealth.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.assuric.com/anima-health/public/compliance
- group: auth
  href: https://artifacts.apis.io/anima/security/anima-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anima-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anima/security/anima-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anima-domain-security.yml
- group: design
  href: https://artifacts.apis.io/anima/conformance/anima-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anima-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anima/llms/anima-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anima-llms.txt
- group: auth
  href: https://artifacts.apis.io/anima/well-known/anima-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anima-help-security.txt
- group: agent
  href: https://artifacts.apis.io/anima/well-known/anima-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anima-well-known.yml
- group: other
  href: https://artifacts.apis.io/anima/hosts/anima-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anima-hosts.yml
- group: build
  href: https://artifacts.apis.io/anima/integrations/anima-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anima-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anima/vendors/anima-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anima-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.animahealth.com/public
- group: company
  title: ''
  type: Website
  url: https://www.animahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.animahealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.animahealth.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.animahealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.animahealth.com/privacy-policy
coverage:
  checked: '2026-12-09'
  detail: Anima sells its GP triage, documents and scribe products to NHS practices through sales and G-Cloud 15; its site, llms.txt, sitemap and help centre document EMIS/SystmOne (IM1) integrations but no public API, and api.animahealth.com answers a bare 403 {"message":"Forbidden"} at its root.
  evidence:
  - status: 200
    url: https://www.animahealth.com/llms.txt
  - status: 404
    url: https://www.animahealth.com/openapi.json
  - status: 403
    url: https://api.animahealth.com/
  - status: 200
    url: https://help.animahealth.com/en/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Anima is a UK integrated care platform built by clinicians for primary, secondary and neighbourhood care, made by Continuum Health Limited. It gives NHS GP practices and care teams online triage and consultation, AI clinical document processing with SNOMED coding, an ambient AI medical scribe, an AI telephone receptionist, secondary-care referrals and analytics, integrated with EMIS and SystmOne. Anima publishes no public developer API.
image: https://www.animahealth.com/apple-icon.png
layout: provider
modified: '2026-12-09'
name: Anima
nav: Providers
network: true
overview: 'Anima is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Primary Care, triage, and Clinical Documentation.


  Anima''s developer surface includes getting-started guide, documentation, engineering blog, support, and 14 more developer resources.'
plans:
- name: Anima Plans Pricing
  plan_count: 0
  slug: anima-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 12.1
      score: 18.6
      weight: 0.15
    base: 21.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 22.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Anima Domain Security
  slug: anima-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Anima Trust Center
  slug: anima-trust-center
  summary_line: Cyber Essentials Plus, Cyber Essentials, DCB0129, DSPT, DTAC, GDPR
slug: anima
tags:
- Company
- Healthcare
- Primary Care
- triage
- Clinical Documentation
- Artificial Intelligence
- NHS
- Medical Scribe
website: https://www.animahealth.com/
---
