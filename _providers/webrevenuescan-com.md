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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: WebRevenue Scan Agentic Access
  operation_count: 29
  slug: webrevenuescan-com-agentic-access
  summary_line: 29 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.webrevenuescan.com
  baseurl_source: declared
  description: The Account API from WebRevenue Scan — 4 operation(s) for account.
  name: WebRevenue Scan Account API
  slug: webrevenuescan-com-account-api
- baseURL: https://api.webrevenuescan.com
  baseurl_source: declared
  description: The Jobs API from WebRevenue Scan — 12 operation(s) for jobs.
  name: WebRevenue Scan Jobs API
  slug: webrevenuescan-com-jobs-api
- baseURL: https://api.webrevenuescan.com
  baseurl_source: declared
  description: The Meta API from WebRevenue Scan — 2 operation(s) for meta.
  name: WebRevenue Scan Meta API
  slug: webrevenuescan-com-meta-api
- baseURL: https://api.webrevenuescan.com
  baseurl_source: declared
  description: The Scans API from WebRevenue Scan — 10 operation(s) for scans.
  name: WebRevenue Scan Scans API
  slug: webrevenuescan-com-scans-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/webrevenuescan-com/agentic-access/webrevenuescan-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webrevenuescan-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/webrevenuescan-com/rules/webrevenuescan-com-rules.yml
  title: ''
  type: Spectral
  url: rules/webrevenuescan-com-rules.yml
- group: design
  href: https://artifacts.apis.io/webrevenuescan-com/json-ld/webrevenuescan-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webrevenuescan-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/webrevenuescan-com/vocabulary/webrevenuescan-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webrevenuescan-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/webrevenuescan-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/webrevenuescan-com/data-model/webrevenuescan-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webrevenuescan-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/webrevenuescan-com/conventions/webrevenuescan-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/webrevenuescan-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/webrevenuescan-com/conventions/webrevenuescan-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webrevenuescan-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/webrevenuescan-com/errors/webrevenuescan-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webrevenuescan-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webrevenuescan-com/conformance/webrevenuescan-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webrevenuescan-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/webrevenuescan-com/hosts/webrevenuescan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webrevenuescan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/webrevenuescan-com/vendors/webrevenuescan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webrevenuescan-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/webrevenuescan-com/authentication/webrevenuescan-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webrevenuescan-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/webrevenuescan-com/security/webrevenuescan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webrevenuescan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webrevenuescan.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webrevenuescan.com/privacy
created: '2026-11-28'
description: WebRevenue Scan provides web agencies with curated lists of local businesses that have website faults. The service scans public websites of businesses such as dentists, law firms, trades, and clinics, identifying issues like slow loading, missing contact forms, insecure connections, and broken links. Agencies receive a pack of businesses with at least two confirmed faults, including contact details and a review page to facilitate outreach. The platform aims to help agencies grow by targeting businesses that need website improvements, offering a free starter pack and paid subscription plans.
json_schemas:
- name: JobAccepted
  property_count: 10
  slug: webrevenuescan-com-job-accepted
- name: Job
  property_count: 13
  slug: webrevenuescan-com-job
- name: ScanResult
  property_count: 16
  slug: webrevenuescan-com-scan-result
- name: Tool
  property_count: 10
  slug: webrevenuescan-com-tool
- name: Usage
  property_count: 16
  slug: webrevenuescan-com-usage
jsonld:
- class_count: 7
  name: Webrevenuescan Com Context
  property_count: 56
  slug: webrevenuescan-com-context
layout: provider
modified: '2026-11-28'
name: WebRevenue Scan
nav: Providers
network: true
overview: 'WebRevenue Scan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Jobs API, Meta API, and 1 more. Tagged areas include Web Revenue, SEO, Marketing, Local Business, and Website Audit.


  The WebRevenue Scan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WebRevenue Scan''s developer surface includes authentication and 15 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: WebRevenue Scan API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 6
  slug: webrevenuescan-com-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.97
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 13.4
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WebRevenue Scan Authentication
  slug: webrevenuescan-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: WebRevenue Scan Domain Security
  slug: webrevenuescan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: webrevenuescan-com-full-audit-job
  slug: webrevenuescan-com-full-audit-job
  url: https://artifacts.apis.io/webrevenuescan-com/skills/webrevenuescan-com-full-audit-job.md
- name: webrevenuescan-com-view-account-usage
  slug: webrevenuescan-com-view-account-usage
  url: https://artifacts.apis.io/webrevenuescan-com/skills/webrevenuescan-com-view-account-usage.md
slug: webrevenuescan-com
tags:
- Web Revenue
- SEO
- Marketing
- Local Business
- Website Audit
website: https://webrevenuescan.com/
---
