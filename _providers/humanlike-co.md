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
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Humanlike AI hiring platform, as described in the MCP hiring documentation.
  name: Humanlike Hiring API
  slug: humanlike-hiring-api
- baseURL: https://humanlike.co
  baseurl_source: declared
  description: 'Humanlike AI API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Humanlike AI API
  slug: humanlike-co-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/humanlike-co/rules/humanlike-co-rules.yml
  title: ''
  type: Spectral
  url: rules/humanlike-co-rules.yml
- group: design
  href: https://artifacts.apis.io/humanlike-co/vocabulary/humanlike-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/humanlike-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/humanlike-co/conformance/humanlike-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humanlike-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/humanlike-co/well-known/humanlike-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanlike-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/humanlike-co/hosts/humanlike-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanlike-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/humanlike-co/vendors/humanlike-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humanlike-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humanlike.co/terms
- group: operate
  title: ''
  type: Support
  url: https://humanlike.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humanlike.co/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://humanlike.co/press
- group: docs
  title: ''
  type: Documentation
  url: https://humanlike.co/docs/mcp/hiring
- group: operate
  title: ''
  type: ChangeLog
  url: https://humanlike.co/changelog
- group: auth
  href: https://artifacts.apis.io/humanlike-co/security/humanlike-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanlike-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humanlike.co/
coverage:
  checked: '2026-11-12'
  detail: Documentation is served as HTML without a public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://humanlike.co/docs/mcp/hiring
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Humanlike AI is a free AI recruiter that conducts lifelike avatar interviews in over 30 languages, available any hour. It provides scorecards, transcripts, and ranked shortlists to streamline hiring processes for companies worldwide.
image: https://humanlike.co/api/og
layout: provider
modified: '2026-11-11'
name: Humanlike AI
nav: Providers
network: true
overview: 'Humanlike AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Recruiting, Human Resources, and Avatars.


  The Humanlike AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Humanlike AI''s developer surface includes support, documentation, changelog, and 11 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Humanlike AI API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: humanlike-co-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 18.8
      score: 20.3
      weight: 0.15
    base: 21.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.22
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 22.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humanlike-co/humanlike-co-2026-12-08T215420.png
security:
- kind: domain-security
  name: Humanlike AI Domain Security
  slug: humanlike-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: humanlike-co
tags:
- Company
- Artificial Intelligence
- Recruiting
- Human Resources
- Avatars
website: https://humanlike.co/
---
