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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: Cofferdock Agentic Access
  operation_count: 50
  slug: cofferdock-com-agentic-access
  summary_line: 50 operations · 42 acting
api_count: 1
apis:
- baseURL: https://api.cofferdock.com
  baseurl_source: declared
  description: Plan and credits.
  name: Cofferdock Account API
  slug: cofferdock-com-account-api
- baseURL: https://api.cofferdock.com
  baseurl_source: declared
  description: Small helpers for workflows.
  name: Cofferdock Data API
  slug: cofferdock-com-data-api
- baseURL: https://api.cofferdock.com
  baseurl_source: declared
  description: Convert between document and data formats.
  name: Cofferdock Documents API
  slug: cofferdock-com-documents-api
- baseURL: https://api.cofferdock.com
  baseurl_source: declared
  description: Zips and temporary downloads.
  name: Cofferdock Files API
  slug: cofferdock-com-files-api
- baseURL: https://api.cofferdock.com
  baseurl_source: declared
  description: Create or transform images.
  name: Cofferdock Images API
  slug: cofferdock-com-images-api
- baseURL: https://api.cofferdock.com
  baseurl_source: declared
  description: Create and edit PDFs.
  name: Cofferdock PDF API
  slug: cofferdock-com-pdf-api
- baseURL: https://api.cofferdock.com
  baseurl_source: declared
  description: Check emails, phones and IBANs.
  name: Cofferdock Validation API
  slug: cofferdock-com-validation-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/cofferdock-com/agentic-access/cofferdock-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cofferdock-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cofferdock-com/rules/cofferdock-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cofferdock-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cofferdock-com/vocabulary/cofferdock-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cofferdock-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cofferdock-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/cofferdock-com/authentication/cofferdock-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cofferdock-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cofferdock-com/errors/cofferdock-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cofferdock-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cofferdock-com/conformance/cofferdock-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cofferdock-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cofferdock-com/llms/cofferdock-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cofferdock-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cofferdock-com/well-known/cofferdock-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cofferdock-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cofferdock-com/hosts/cofferdock-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cofferdock-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cofferdock.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cofferdock.com/privacy
- group: start
  title: ''
  type: Login
  url: https://cofferdock.com/login
- group: company
  title: ''
  type: Blog
  url: https://cofferdock.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.cofferdock.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://cofferdock.com/html-to-image
- group: auth
  href: https://artifacts.apis.io/cofferdock-com/security/cofferdock-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofferdock-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cofferdock.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://cofferdock.com/openapi.json
  - status: null
    url: https://api.cofferdock.com/openapi.json
  - status: 401
    url: https://cofferdock.com/mcp
  - status: 401
    url: https://api.cofferdock.com/mcp
  - status: 200
    url: https://cofferdock.com/
  reason: partner-login
  state: gated
created: '2026-11-04'
description: 'cofferdock-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://cofferdock.com/static/og.png
layout: provider
modified: '2026-11-04'
name: Cofferdock
nav: Providers
network: true
overview: 'Cofferdock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Data API, Documents API, and 4 more. Tagged areas include QR Codes, Screenshots, and Automation.


  The Cofferdock catalog on APIs.io includes 1 Spectral governance ruleset.


  Cofferdock''s developer surface includes authentication, engineering blog, API reference, and 15 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Cofferdock API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 7
  slug: cofferdock-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 27.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cofferdock Authentication
  slug: cofferdock-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cofferdock Domain Security
  slug: cofferdock-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: html-to-image
  slug: cofferdock-com-html-to-image
  url: https://artifacts.apis.io/cofferdock-com/skills/cofferdock-com-html-to-image.md
slug: cofferdock-com
tags:
- QR Codes
- Screenshots
- Automation
website: https://cofferdock.com/
---
