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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FaxOnline Agentic Access
  operation_count: 2
  slug: faxonline-app-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://faxonline.app
  baseurl_source: declared
  description: The Fax API from FaxOnline — 1 operation(s) for fax.
  name: FaxOnline Fax API
  slug: faxonline-app-fax-api
- baseURL: https://faxonline.app
  baseurl_source: declared
  description: The Up API from FaxOnline — 1 operation(s) for up.
  name: FaxOnline Up API
  slug: faxonline-app-up-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/faxonline-app/capabilities/faxonline-app-capability-edges.yml
  title: FaxOnline Business Capability Map
  type: CapabilityMap
  url: capabilities/faxonline-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/faxonline-app/agentic-access/faxonline-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/faxonline-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/faxonline-app/rules/faxonline-app-rules.yml
  title: ''
  type: Spectral
  url: rules/faxonline-app-rules.yml
- group: design
  href: https://artifacts.apis.io/faxonline-app/conformance/faxonline-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/faxonline-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/faxonline-app/llms/faxonline-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faxonline-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/faxonline-app/well-known/faxonline-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faxonline-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/faxonline-app/hosts/faxonline-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faxonline-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/faxonline-app/vendors/faxonline-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faxonline-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faxonline.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faxonline.app/privacy
- group: auth
  href: https://artifacts.apis.io/faxonline-app/security/faxonline-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faxonline-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faxonline.app/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://faxonline.app/.well-known/agent-skills/index.json
created: '2026-11-07'
description: FaxOnline provides a browser-based, one-time online fax service for sending documents to US fax numbers without requiring an account or subscription. Users upload a PDF or supported file, enter the recipient fax number and email, pay a flat $7 fee, and receive delivery status via email. The service emphasizes privacy, deleting documents after processing, and uses Stripe for secure payments. It targets occasional outbound fax needs, offering a free one-page fax and clear pricing, with no recurring plans.
image: https://faxonline.app/images/og-default.png
layout: provider
modified: '2026-11-07'
name: FaxOnline
nav: Providers
network: true
overview: 'FaxOnline publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Fax API and Up API. Tagged areas include Fax, Online, One-Time, US Fax, and Payments.


  The FaxOnline catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: FaxOnline API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: faxonline-app-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.07
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 46.0
    developer_ergonomics: 6.3
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: FaxOnline Domain Security
  slug: faxonline-app-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: faxonline-app
tags:
- Fax
- Online
- One-Time
- US Fax
- Payments
website: https://faxonline.app/
---
