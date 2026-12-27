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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation hosted at https://api.first.org/ provides information about the First EPSS services.
  name: First EPSS API
  slug: first-epss-api
- description: 'FIRST API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: FIRST API
  slug: first-org-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/first-org/rules/first-org-rules.yml
  title: ''
  type: Spectral
  url: rules/first-org-rules.yml
- group: design
  href: https://artifacts.apis.io/first-org/json-ld/first-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/first-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/first-org/vocabulary/first-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/first-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/first-org/data-model/first-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/first-org-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.first.org/about/policies
- group: design
  href: https://artifacts.apis.io/first-org/conformance/first-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/first-org-conformance.yml
- group: auth
  href: https://artifacts.apis.io/first-org/well-known/first-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/first-org-security.txt
- group: auth
  href: https://artifacts.apis.io/first-org/well-known/first-org-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/first-org-portal-security.txt
- group: auth
  href: https://artifacts.apis.io/first-org/well-known/first-org-first-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/first-org-first-security.txt
- group: auth
  href: https://artifacts.apis.io/first-org/well-known/first-org-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/first-org-api-security.txt
- group: agent
  href: https://artifacts.apis.io/first-org/well-known/first-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/first-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/first-org/hosts/first-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/first-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/first-org/vendors/first-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/first-org-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.first.org/support/home
- group: company
  title: ''
  type: Newsroom
  url: https://www.first.org/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.first.org/cvss/v2/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FIRSTdotorg
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.first.org/newsroom/releases
- group: company
  title: ''
  type: Blog
  url: https://www.first.org/blog
- group: auth
  href: https://artifacts.apis.io/first-org/security/first-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/first-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/first-org/security/first-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://first.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.first.org/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.first.org
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.first.org/about/policies/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.first.org/about/policies/terms
coverage:
  checked: '2026-11-16'
  detail: The provider's documentation at https://api.first.org/ is public HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other spec was found.
  evidence:
  - status: 200
    url: https://api.first.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: The Forum of Incident Response and Security Testing (FIRST) is a global, not‑for‑profit organization that brings together security professionals, researchers, and vendors to improve the state of cybersecurity. It provides a collaborative community, develops standards, hosts events, runs training and certification programs, and maintains resources such as the Exploit Prediction Scoring System (EPSS). FIRST’s mission is to foster cooperation and knowledge sharing to enhance incident response and security testing worldwide.
image: https://www.first.org/_/img/first-big-icon.png
json_schemas:
- name: GetTeamsResponse
  property_count: 7
  slug: first-org-get-teams-response
jsonld:
- class_count: 1
  name: First Org Context
  property_count: 7
  slug: first-org-context
layout: provider
modified: '2026-11-16'
name: FIRST
nav: Providers
network: true
overview: 'FIRST is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Community, Standards, Training, and Non-Profit.


  The FIRST catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FIRST''s developer surface includes support, changelog, engineering blog, documentation, and 22 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: FIRST API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 1
  slug: first-org-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    base: 25.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.56
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 28.6
  previous_composite: 28.6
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
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FIRST Domain Security
  slug: first-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FIRST Vulnerability Disclosure
  slug: first-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: first-org
tags:
- Security
- Community
- Standards
- Training
- Non-Profit
website: https://first.org/
---
