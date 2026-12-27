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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Puttshack Agentic Access
  operation_count: 30
  slug: puttshack-agentic-access
  summary_line: 30 operations · 17 acting
api_count: 1
apis:
- description: API for Puttshack services (details not publicly documented)
  name: Puttshack API
  slug: puttshack-api
- baseURL: https://www.puttshack.com
  baseurl_source: declared
  description: The logging-controller API from Puttshack, for logging-controller.
  name: Puttshack Logging Controller API
  slug: puttshack-logging-controller-api
- baseURL: https://www.puttshack.com
  baseurl_source: declared
  description: The proxy-controller API from Puttshack, for proxy-controller.
  name: Puttshack Proxy Controller API
  slug: puttshack-proxy-controller-api
- baseURL: https://www.puttshack.com
  baseurl_source: declared
  description: The version API from Puttshack, for version.
  name: Puttshack Version API
  slug: puttshack-version-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/puttshack/agentic-access/puttshack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/puttshack-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/puttshack/rules/puttshack-rules.yml
  title: ''
  type: Spectral
  url: rules/puttshack-rules.yml
- group: design
  href: https://artifacts.apis.io/puttshack/json-ld/puttshack-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/puttshack-context.jsonld
- group: design
  href: https://artifacts.apis.io/puttshack/vocabulary/puttshack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/puttshack-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/puttshack/data-model/puttshack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/puttshack-data-model.yml
- group: design
  href: https://artifacts.apis.io/puttshack/conformance/puttshack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/puttshack-conformance.yml
- group: agent
  href: https://artifacts.apis.io/puttshack/llms/puttshack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/puttshack-llms.txt
- group: other
  href: https://artifacts.apis.io/puttshack/hosts/puttshack-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/puttshack-hosts.yml
- group: other
  href: https://artifacts.apis.io/puttshack/vendors/puttshack-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/puttshack-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.puttshack.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.puttshack.com/support
- group: start
  title: ''
  type: Sandbox
  url: https://www.puttshack.com/parties/sandbox/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.puttshack.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.puttshack.com/press/
- group: company
  title: ''
  type: Blog
  url: https://www.puttshack.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/puttshack
- group: auth
  href: https://artifacts.apis.io/puttshack/authentication/puttshack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/puttshack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/puttshack/security/puttshack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puttshack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.puttshack.com
coverage:
  checked: '2026-12-20'
  detail: The API documentation returns an OpenAPI spec unrelated to Puttshack, providing no usable contract.
  evidence:
  - status: 200
    url: https://www.puttshack.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Puttshack provides upscale, technology‑infused mini‑golf venues that combine a high‑tech scoring system, a full‑service bar and restaurant, and event spaces for parties, corporate gatherings, and celebrations. Their Trackaball™ technology automatically records strokes and scores, while locations across the US and UK offer themed promotions, food and drink menus, and a loyalty Perks program.
image: https://www.puttshack.com/wp-content/uploads/2026/04/homepage-mainheader-right-1024x1024.png
jsonld:
- class_count: 1
  name: Puttshack Context
  property_count: 3
  slug: puttshack-context
layout: provider
modified: '2026-12-20'
name: Puttshack
nav: Providers
network: true
overview: 'Puttshack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Logging Controller API, Proxy Controller API, Version API, and 1 more. Tagged areas include Mini Golf, Venue, Food and Beverage, Event, and Corporate Events.


  The Puttshack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Puttshack''s developer surface includes support, sandbox, engineering blog, authentication, and 15 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Puttshack API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: puttshack-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Puttshack Authentication
  slug: puttshack-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Puttshack Domain Security
  slug: puttshack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: puttshack
tags:
- Mini Golf
- Venue
- Food and Beverage
- Event
- Corporate Events
website: https://www.puttshack.com
---
