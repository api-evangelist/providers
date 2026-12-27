---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'GNU Wget is a free command-line utility for non-interactive downloading of files from the web using HTTP, HTTPS, FTP, and FTPS. It supports recursive downloading, resume of aborted downloads, website '
  name: Wget
  slug: wget
- description: GNU Wget2 is the next-generation successor to GNU Wget, built from scratch around libwget. It is multi-threaded, supports HTTP/2, HTTP compression, parallel connections, If-Modified-Since headers, plu
  name: Wget2
  slug: wget2
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/wget/plans/wget-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wget-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wget/rate-limits/wget-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wget-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wget/finops/wget-finops.yml
  title: ''
  type: FinOps
  url: finops/wget-finops.yml
- group: auth
  href: https://artifacts.apis.io/wget/security/wget-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wget-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gnu.org/software/wget/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gnu.org/software/wget/manual/
- group: build
  title: ''
  type: Source Code
  url: https://git.savannah.gnu.org/cgit/wget.git
- group: build
  title: ''
  type: GitHubOrganization
  url: https://gitlab.com/gnuwget
- group: other
  title: ''
  type: Mailing List
  url: https://lists.gnu.org/mailman/listinfo/bug-wget
- group: other
  title: ''
  type: Bug Tracker
  url: https://savannah.gnu.org/bugs/?group=wget
- group: other
  title: ''
  type: Download
  url: https://ftp.gnu.org/gnu/wget/
- group: commercial
  title: ''
  type: License
  url: https://www.gnu.org/licenses/gpl-3.0.html
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/wget/refs/heads/main/vocabulary/wget-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/wget/refs/heads/main/json-ld/wget-context.jsonld
created: '2026-03-27'
description: GNU Wget is a free, open-source command-line utility for non-interactive downloading of files from the web using HTTP, HTTPS, FTP, and FTPS protocols. It supports recursive downloading, resuming aborted downloads, mirroring websites, proxy support, and can be run from scripts and cron jobs. Wget2 is the next-generation successor, written from scratch with multi-threading, HTTP/2, and a plugin API via libwget.
finops:
- has_sources: false
  method: generated
  name: Wget Finops
  primary_unit: request
  service_category: API
  slug: wget-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wget.png
json_schemas:
- name: Wget Download Request
  property_count: 25
  slug: wget-download-request
- name: Wget2 Plugin
  property_count: 4
  slug: wget2-plugin
json_structures:
- name: Wget Download Request Structure
  property_count: 0
  slug: wget-download-request-structure
- name: Wget2 Plugin Structure
  property_count: 0
  slug: wget2-plugin-structure
jsonld:
- class_count: 48
  name: Wget Context
  property_count: 0
  slug: wget-context
layout: provider
modified: '2026-05-03'
name: Wget
nav: Providers
network: true
overview: 'Wget is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CLI, Clients, HTTP Client, File Download, and Open Source.


  The Wget catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wget''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: Wget Plans Pricing
  plan_count: 3
  slug: wget-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Wget Rate Limits
  slug: wget-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wget — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wget-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.89
  coverage:
    artifact_dirs: 12
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 27.0
    developer_ergonomics: 15.1
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 21.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wget/wget-2026-06-20T201415.png
security:
- kind: domain-security
  name: Wget Domain Security
  slug: wget-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wget
tags:
- CLI
- Clients
- HTTP Client
- File Download
- Open Source
- GNU
website: https://www.gnu.org/software/wget/
---
