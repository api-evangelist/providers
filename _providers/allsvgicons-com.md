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
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic access to the SVG icon catalog and related tools.
  name: All SVG Icons API
  slug: all-svg-icons-api
- baseURL: https://i.allsvgicons.com
  baseurl_source: declared
  description: 'All SVG Icons API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: All SVG Icons API
  slug: allsvgicons-com-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/allsvgicons-com/capabilities/allsvgicons-com-capability-edges.yml
  title: All SVG Icons Business Capability Map
  type: CapabilityMap
  url: capabilities/allsvgicons-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/allsvgicons-com/rules/allsvgicons-com-rules.yml
  title: ''
  type: Spectral
  url: rules/allsvgicons-com-rules.yml
- group: design
  href: https://artifacts.apis.io/allsvgicons-com/json-ld/allsvgicons-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allsvgicons-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/allsvgicons-com/vocabulary/allsvgicons-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allsvgicons-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/allsvgicons-com/data-model/allsvgicons-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allsvgicons-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/allsvgicons-com/changelog/allsvgicons-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/allsvgicons-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/allsvgicons-com/conformance/allsvgicons-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allsvgicons-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/allsvgicons-com/llms/allsvgicons-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allsvgicons-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/allsvgicons-com/well-known/allsvgicons-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allsvgicons-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/allsvgicons-com/hosts/allsvgicons-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allsvgicons-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/allsvgicons-com/vendors/allsvgicons-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allsvgicons-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allsvgicons.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allsvgicons.com/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://allsvgicons.com/collections/developer/
- group: operate
  title: ''
  type: ChangeLog
  url: https://allsvgicons.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://allsvgicons.com/blog/
- group: auth
  href: https://artifacts.apis.io/allsvgicons-com/security/allsvgicons-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allsvgicons-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allsvgicons.com/
- group: commercial
  href: https://artifacts.apis.io/allsvgicons-com/terms/allsvgicons-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allsvgicons-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allsvgicons-com/privacy/allsvgicons-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allsvgicons-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allsvgicons-com/eligibility/allsvgicons-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allsvgicons-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/allsvgicons-com/ai-preferences/allsvgicons-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allsvgicons-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/allsvgicons-com/data-license/allsvgicons-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allsvgicons-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No public API base URL or machine‑readable contract was found on the provider's site.
  evidence:
  - status: 200
    url: https://allsvgicons.com/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: All SVG Icons provides a free and open‑source collection of SVG icon libraries, offering a searchable catalog of over 400 k icons across dozens of packs. The site includes tools such as an SVG optimizer, sprite maker, favicon generator, and AI‑ready MCP for agents. It serves developers, designers, and AI applications looking for royalty‑free vector icons and related utilities.
image: https://allsvgicons.com/og.png
json_schemas:
- name: GetMcpResponse
  property_count: 1
  slug: allsvgicons-com-get-mcp-response
- name: PostMcpRequest
  property_count: 4
  slug: allsvgicons-com-post-mcp-request
- name: PostMcpResponse
  property_count: 4
  slug: allsvgicons-com-post-mcp-response
jsonld:
- class_count: 3
  name: Allsvgicons Com Context
  property_count: 7
  slug: allsvgicons-com-context
layout: provider
modified: '2026-11-01'
name: All SVG Icons
nav: Providers
network: true
overview: 'All SVG Icons is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Icon, Open Source, Design, Developer Tools, and Artificial Intelligence.


  The All SVG Icons catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  All SVG Icons'' developer surface includes changelog, engineering blog, and 21 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: All SVG Icons API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: allsvgicons-com-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 25.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.76
  coverage:
    artifact_dirs: 24
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 21.9
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: All SVG Icons Domain Security
  slug: allsvgicons-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allsvgicons-com
tags:
- Icon
- Open Source
- Design
- Developer Tools
- Artificial Intelligence
- Company
website: https://allsvgicons.com/
---
