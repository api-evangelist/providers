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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.pelica.com/trust
- group: auth
  title: ''
  type: Security
  url: https://www.pelica.com/trust
- group: design
  href: https://artifacts.apis.io/pelica/conformance/pelica-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pelica-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pelica/llms/pelica-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pelica-llms.txt
- group: auth
  href: https://artifacts.apis.io/pelica/well-known/pelica-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pelica-security.txt
- group: agent
  href: https://artifacts.apis.io/pelica/well-known/pelica-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pelica-well-known.yml
- group: other
  href: https://artifacts.apis.io/pelica/hosts/pelica-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pelica-hosts.yml
- group: build
  href: https://artifacts.apis.io/pelica/integrations/pelica-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pelica-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pelica/vendors/pelica-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pelica-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.pelica.com/team/lalit-kundu
- group: docs
  title: ''
  type: Documentation
  url: https://www.pelica.com/guides
- group: auth
  href: https://artifacts.apis.io/pelica/security/pelica-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pelica-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pelica/security/pelica-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pelica-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pelica/security/pelica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pelica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pelica.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pelica.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pelica.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pelica.com/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://www.pelica.com/trust
- group: other
  title: ''
  type: DataResidency
  url: https://www.pelica.com/trust
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.pelica.com/trust
coverage:
  checked: '2026-12-23'
  detail: Pelica Health sells a demo-led, HIPAA-scoped value-based-care platform whose site, llms.txt index and Trust Center describe data ingestion (claims, FHIR/HL7, payer SFTP) and EMR overlays but publish no developer docs, API reference, spec, SDK or MCP endpoint.
  evidence:
  - status: 200
    url: https://www.pelica.com/llms.txt
  - status: 200
    url: https://www.pelica.com/
  - status: 200
    url: https://www.pelica.com/trust
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pelica provides an AI‑driven platform that creates a single canonical record and role‑specific copilots to support quality, risk adjustment, pharmacy adherence, provider network coordination, and care management. The solution is sold to health plans, Medicare Advantage and dual‑eligible programs, IPAs, ACOs, and medical groups that need real‑time data integration across claims, EHR, pharmacy and lab sources.
image: https://www.pelica.com/og-image.png
layout: provider
modified: '2026-12-23'
name: Pelica Health
nav: Providers
network: true
overview: 'Pelica Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Value-Based Care, Risk Adjustment, Quality Management, and Pharmacy Adherence.


  Pelica Health''s developer surface includes documentation, engineering blog, and 19 more developer resources.'
plans:
- name: Pelica Health Plans Pricing
  plan_count: 0
  slug: pelica-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 12.1
      score: 37.7
      weight: 0.15
    base: 18.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 9.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 37.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pelica Health Domain Security
  slug: pelica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pelica Health Vulnerability Disclosure
  slug: pelica-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pelica Health Trust Center
  slug: pelica-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, HIPAA
slug: pelica
tags:
- Artificial Intelligence
- Value-Based Care
- Risk Adjustment
- Quality Management
- Pharmacy Adherence
- Care Management
- Healthcare
- Medicare Advantage
website: https://www.pelica.com/
---
