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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer documentation for ResourceSpace API, describing available endpoints and usage.
  name: ResourceSpace API
  slug: resourcespace-api-2
- description: 'ResourceSpace API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: ResourceSpace API
  slug: resourcespace-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/resourcespace/rules/resourcespace-rules.yml
  title: ''
  type: Spectral
  url: rules/resourcespace-rules.yml
- group: design
  href: https://artifacts.apis.io/resourcespace/json-ld/resourcespace-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/resourcespace-context.jsonld
- group: design
  href: https://artifacts.apis.io/resourcespace/vocabulary/resourcespace-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/resourcespace-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/resourcespace/data-model/resourcespace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/resourcespace-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.resourcespace.com/knowledge-base/search.php?search=security&uri=%2Fsecurity
- group: design
  href: https://artifacts.apis.io/resourcespace/conformance/resourcespace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resourcespace-conformance.yml
- group: auth
  href: https://artifacts.apis.io/resourcespace/well-known/resourcespace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/resourcespace-security.txt
- group: auth
  href: https://artifacts.apis.io/resourcespace/well-known/resourcespace-resourcespace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/resourcespace-resourcespace-security.txt
- group: auth
  href: https://artifacts.apis.io/resourcespace/well-known/resourcespace-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/resourcespace-partners-security.txt
- group: agent
  href: https://artifacts.apis.io/resourcespace/well-known/resourcespace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resourcespace-well-known.yml
- group: other
  href: https://artifacts.apis.io/resourcespace/hosts/resourcespace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resourcespace-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.resourcespace.com/glossary/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.resourcespace.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.resourcespace.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.resourcespace.com/features/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.resourcespace.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.resourcespace.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.resourcespace.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.resourcespace.com/knowledge-base/api/login
- group: other
  title: ''
  type: Leadership
  url: https://www.resourcespace.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://www.resourcespace.com/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.resourcespace.com/knowledge-base/developers/
- group: company
  title: ''
  type: Blog
  url: https://www.resourcespace.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/resourcespace
- group: auth
  href: https://artifacts.apis.io/resourcespace/security/resourcespace-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/resourcespace-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/resourcespace/security/resourcespace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/resourcespace-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/resourcespace/security/resourcespace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resourcespace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resourcespace.com/
coverage:
  checked: '2026-11-16'
  detail: Developer portal provides HTML docs but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.resourcespace.com/knowledge-base/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: ResourceSpace provides open source digital asset management (DAM) software that enables organisations to organise, control, integrate and share digital assets. It serves museums, academic institutions, charities, public sector bodies, brand and product teams, and other organisations that need secure, searchable, and customizable asset management solutions.
json_schemas:
- name: PostFindSimilarFacesRequest
  property_count: 3
  slug: resourcespace-post-find-similar-faces-request
jsonld:
- class_count: 1
  name: Resourcespace Context
  property_count: 3
  slug: resourcespace-context
layout: provider
modified: '2026-11-16'
name: ResourceSpace
nav: Providers
network: true
overview: 'ResourceSpace is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Asset Management, Open Source, Media Management, and Ethical.


  The ResourceSpace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ResourceSpace''s developer surface includes support, pricing, getting-started guide, engineering blog, and 24 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: ResourceSpace API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: resourcespace-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    base: 31.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.02
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.2
    catalog_earned_first_party: 0.0
    catalog_gap: 73.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 16.7
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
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
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ResourceSpace Domain Security
  slug: resourcespace-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ResourceSpace Vulnerability Disclosure
  slug: resourcespace-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ResourceSpace Trust Center
  slug: resourcespace-trust-center
  summary_line: GDPR
slug: resourcespace
tags:
- Digital Asset Management
- Open Source
- Media Management
- Ethical
website: https://resourcespace.com/
---
