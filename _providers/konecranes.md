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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides real-time equipment and maintenance data via REST endpoints. Documentation at the developer portal.
  name: Konecranes Cloud API
  slug: konecranes-cloud-api
- baseURL: https://ident.konecranes.com
  baseurl_source: declared
  description: 'Konecranes API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Konecranes API
  slug: konecranes-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/konecranes/rules/konecranes-rules.yml
  title: ''
  type: Spectral
  url: rules/konecranes-rules.yml
- group: design
  href: https://artifacts.apis.io/konecranes/json-ld/konecranes-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/konecranes-context.jsonld
- group: design
  href: https://artifacts.apis.io/konecranes/vocabulary/konecranes-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/konecranes-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/konecranes/data-model/konecranes-data-model.yml
  title: ''
  type: DataModel
  url: data-model/konecranes-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.konecranes.com/about/cybersecurity/vulnerability-disclosure-procedure
- group: design
  href: https://artifacts.apis.io/konecranes/conformance/konecranes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/konecranes-conformance.yml
- group: auth
  href: https://artifacts.apis.io/konecranes/well-known/konecranes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/konecranes-security.txt
- group: agent
  href: https://artifacts.apis.io/konecranes/well-known/konecranes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/konecranes-well-known.yml
- group: other
  href: https://artifacts.apis.io/konecranes/hosts/konecranes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/konecranes-hosts.yml
- group: other
  href: https://artifacts.apis.io/konecranes/vendors/konecranes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/konecranes-vendors.yml
- group: auth
  href: https://artifacts.apis.io/konecranes/security/konecranes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/konecranes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/konecranes/security/konecranes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/konecranes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.konecranes.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.konecranes.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.konecranes.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.konecranes.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.konecranes.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.konecranes.com/data-protection
created: '2026-11-09'
description: Konecranes moves what matters. We are a global leader in material handling solutions, serving a broad range of customers across multiple industries. Our portfolio includes cranes, hoists, and automated handling systems, delivering innovative, safe, and efficient solutions worldwide.
json_schemas:
- name: PostOauthTokenRequest
  property_count: 3
  slug: konecranes-post-oauth-token-request
jsonld:
- class_count: 1
  name: Konecranes Context
  property_count: 3
  slug: konecranes-context
layout: provider
modified: '2026-11-09'
name: Konecranes
nav: Providers
network: true
overview: 'Konecranes is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Material Handling, Lifting Equipment, Industrial Solutions, and Global.


  The Konecranes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Konecranes'' developer surface includes documentation, getting-started guide, support, and 15 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Konecranes API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: konecranes-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 23.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/konecranes/konecranes-2026-12-08T223316.png
security:
- kind: domain-security
  name: Konecranes Domain Security
  slug: konecranes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Konecranes Vulnerability Disclosure
  slug: konecranes-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: konecranes
tags:
- Company
- Material Handling
- Lifting Equipment
- Industrial Solutions
- Global
- Engineering
website: https://www.konecranes.com/
---
