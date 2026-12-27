---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 36.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public REST API for creating and managing invoices, clients, and settings.
  name: Invompt API
  slug: invompt-api
- description: 'Invompt API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Invompt API
  slug: invompt-com-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/invompt-com/capabilities/invompt-com-capability-edges.yml
  title: Invompt Business Capability Map
  type: CapabilityMap
  url: capabilities/invompt-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/invompt-com/rules/invompt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/invompt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/invompt-com/vocabulary/invompt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invompt-com-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://invompt.com/security
- group: auth
  href: https://artifacts.apis.io/invompt-com/authentication/invompt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invompt-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/invompt-com/conformance/invompt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invompt-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/invompt-com/well-known/invompt-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/invompt-com-security.txt
- group: agent
  href: https://artifacts.apis.io/invompt-com/well-known/invompt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invompt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/invompt-com/hosts/invompt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invompt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/invompt-com/vendors/invompt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invompt-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invompt.com/terms
- group: auth
  title: ''
  type: Security
  url: https://invompt.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invompt.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invompt
- group: docs
  title: ''
  type: Documentation
  url: https://invompt.com/docs
- group: auth
  href: https://artifacts.apis.io/invompt-com/security/invompt-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/invompt-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/invompt-com/security/invompt-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/invompt-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/invompt-com/security/invompt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invompt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invompt.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/invompt/invompt-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/invompt/invompt-plugin
coverage:
  checked: '2026-11-12'
  detail: API documentation is rendered as HTML with no machine‑readable OpenAPI spec available.
  evidence:
  - status: 200
    url: https://invompt.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: 'invompt-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://invompt.com/opengraph-image
layout: provider
modified: '2026-11-12'
name: Invompt
nav: Providers
network: true
overview: 'Invompt is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Invoicing and Artificial Intelligence.


  The Invompt catalog on APIs.io includes 1 Spectral governance ruleset.


  Invompt''s developer surface includes authentication, documentation, and 19 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Invompt API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: invompt-com-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 15.1
      score: 27.5
      weight: 0.15
    base: 20.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.88
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.8
    catalog_earned_first_party: 0.0
    catalog_gap: 87.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 18.1
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 22.6
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 21.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Invompt Authentication
  slug: invompt-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Invompt Domain Security
  slug: invompt-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Invompt Vulnerability Disclosure
  slug: invompt-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Invompt Trust Center
  slug: invompt-com-trust-center
  summary_line: SOC 2, PCI DSS
slug: invompt-com
tags:
- Invoicing
- Artificial Intelligence
website: https://invompt.com/
---
