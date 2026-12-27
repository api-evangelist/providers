---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: auth
  href: https://artifacts.apis.io/vetrec/well-known/vetrec-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vetrec-help-security.txt
- group: commercial
  href: https://artifacts.apis.io/vetrec/plans/vetrec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vetrec-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vetrec/changelog/vetrec-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vetrec-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://vetrec.io/security
- group: design
  href: https://artifacts.apis.io/vetrec/lifecycle/vetrec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vetrec-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/vetrec/llms/vetrec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vetrec-llms.txt
- group: agent
  href: https://artifacts.apis.io/vetrec/well-known/vetrec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vetrec-well-known.yml
- group: other
  href: https://artifacts.apis.io/vetrec/hosts/vetrec-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vetrec-hosts.yml
- group: build
  href: https://artifacts.apis.io/vetrec/integrations/vetrec-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vetrec-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vetrec/vendors/vetrec-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vetrec-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.vetrec.io/en/collections/18669587-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.vetrec.io/
- group: auth
  href: https://artifacts.apis.io/vetrec/security/vetrec-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vetrec-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vetrec/security/vetrec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetrec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vetrec.io
- group: company
  title: ''
  type: Blog
  url: https://vetrec.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://vetrec.io/whats-new
- group: company
  title: ''
  type: Newsroom
  url: https://vetrec.io/press
- group: commercial
  title: ''
  type: Pricing
  url: https://vetrec.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vetrec.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vetrec.io/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://vetrec.io/security
- group: operate
  title: ''
  type: Support
  url: https://help.vetrec.io/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vetrec.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tryvetrec/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vetrec.io/privacy-policy
created: '2026-12-24'
description: VetRec is a Y Combinator-backed company building an AI-powered veterinary scribe and clinical documentation platform. It records consults and phone calls to generate SOAP notes, discharges and medical-record recaps, offers a template builder, multi-pet visits, an AI Receptionist that answers clinic calls, texts and chats, and exports notes into practice-management systems such as ezyVet, Instinct, Cornerstone and Vetspire through direct connections and a Chrome Extension. VetRec does not publish a public developer API.
image: https://vetrec.io/og-image.png
layout: provider
modified: '2026-12-24'
name: VetRec
nav: Providers
network: true
overview: 'VetRec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Artificial Intelligence, Medical Scribe, and Clinical Documentation.


  VetRec''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, support, and 20 more developer resources.'
plans:
- name: VetRec Plans Pricing
  plan_count: 3
  slug: vetrec-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 12.1
      score: 18.7
      weight: 0.15
    base: 30.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 38.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VetRec Domain Security
  slug: vetrec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: VetRec Trust Center
  slug: vetrec-trust-center
  summary_line: SOC 2 Type II, HIPAA, GDPR, TX-RAMP Level 1
slug: vetrec
tags:
- Company
- Veterinary
- Artificial Intelligence
- Medical Scribe
- Clinical Documentation
- Healthcare
- Practice Management Integrations
website: https://vetrec.io
---
