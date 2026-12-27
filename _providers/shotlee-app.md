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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Shotlee Agentic Access
  operation_count: 8
  slug: shotlee-app-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://www.shotlee.app
  baseurl_source: declared
  description: The Blog API from Shotlee — 2 operation(s) for blog.
  name: Shotlee Blog API
  slug: shotlee-app-blog-api
- baseURL: https://www.shotlee.app
  baseurl_source: declared
  description: The Health API from Shotlee — 1 operation(s) for health.
  name: Shotlee Health API
  slug: shotlee-app-health-api
- baseURL: https://www.shotlee.app
  baseurl_source: declared
  description: The Llms.txt API from Shotlee — 1 operation(s) for llms.txt.
  name: Shotlee Llms.txt API
  slug: shotlee-app-llms-txt-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/shotlee-app/agentic-access/shotlee-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shotlee-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/shotlee-app/rules/shotlee-app-rules.yml
  title: ''
  type: Spectral
  url: rules/shotlee-app-rules.yml
- group: design
  href: https://artifacts.apis.io/shotlee-app/errors/shotlee-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shotlee-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shotlee-app/conformance/shotlee-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shotlee-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shotlee-app/llms/shotlee-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shotlee-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/shotlee-app/well-known/shotlee-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shotlee-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/shotlee-app/hosts/shotlee-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shotlee-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/shotlee-app/vendors/shotlee-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shotlee-app-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.shotlee.app/guides
- group: company
  title: ''
  type: Blog
  url: https://www.shotlee.app/blog
- group: auth
  href: https://artifacts.apis.io/shotlee-app/security/shotlee-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shotlee-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shotlee.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shotlee.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shotlee.app/terms
created: '2026-11-24'
description: Shotlee is a GLP‑1 and peptide tracking application that helps users monitor and optimize their health journeys. The AI‑powered platform offers comprehensive metrics, community support, and resources such as medication trackers, guides, calculators, and a support center. Available on iOS and Android, Shotlee serves thousands of users tracking GLP‑1 therapies, providing privacy‑focused features and a vibrant community for sharing experiences and insights.
image: https://www.shotlee.app/og-image.png
layout: provider
modified: '2026-11-24'
name: Shotlee
nav: Providers
network: true
overview: 'Shotlee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Blog API, Health API, and Llms.txt API. Tagged areas include Health, Tracking, GLP-1, Peptide, and Mobile.


  The Shotlee catalog on APIs.io includes 1 Spectral governance ruleset.


  Shotlee''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Shotlee API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: shotlee-app-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 34.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.4
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 31.8
    contract_quality: 52.0
    developer_ergonomics: 11.6
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Shotlee Domain Security
  slug: shotlee-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shotlee-app
tags:
- Health
- Tracking
- GLP-1
- Peptide
- Mobile
website: https://shotlee.app/
---
