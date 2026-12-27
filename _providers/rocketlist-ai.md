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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Rocketlist Agentic Access
  operation_count: 8
  slug: rocketlist-ai-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://rocketlist.ai
  baseurl_source: declared
  description: The Companies API from Rocketlist — 2 operation(s) for companies.
  name: Rocketlist Companies API
  slug: rocketlist-ai-companies-api
- baseURL: https://rocketlist.ai
  baseurl_source: declared
  description: The Headline Stats API from Rocketlist — 1 operation(s) for headline stats.
  name: Rocketlist Headline Stats API
  slug: rocketlist-ai-headline-stats-api
- baseURL: https://rocketlist.ai
  baseurl_source: declared
  description: The Health API from Rocketlist — 1 operation(s) for health.
  name: Rocketlist Health API
  slug: rocketlist-ai-health-api
- baseURL: https://rocketlist.ai
  baseurl_source: declared
  description: The Investors API from Rocketlist — 1 operation(s) for investors.
  name: Rocketlist Investors API
  slug: rocketlist-ai-investors-api
- baseURL: https://rocketlist.ai
  baseurl_source: declared
  description: The Jobs API from Rocketlist — 2 operation(s) for jobs.
  name: Rocketlist Jobs API
  slug: rocketlist-ai-jobs-api
- baseURL: https://rocketlist.ai
  baseurl_source: declared
  description: The Public API from Rocketlist — 1 operation(s) for public.
  name: Rocketlist Public API
  slug: rocketlist-ai-public-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/rocketlist-ai/capabilities/rocketlist-ai-capability-edges.yml
  title: Rocketlist Business Capability Map
  type: CapabilityMap
  url: capabilities/rocketlist-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rocketlist-ai/agentic-access/rocketlist-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rocketlist-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rocketlist-ai/rules/rocketlist-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/rocketlist-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rocketlist-ai/errors/rocketlist-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rocketlist-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rocketlist-ai/conformance/rocketlist-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rocketlist-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rocketlist-ai/llms/rocketlist-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rocketlist-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rocketlist-ai/hosts/rocketlist-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rocketlist-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rocketlist-ai/vendors/rocketlist-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rocketlist-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://rocketlist.ai/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://rocketlist.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/rocketlist-ai/security/rocketlist-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocketlist-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rocketlist.ai/
- group: company
  title: ''
  type: About
  url: https://rocketlist.ai/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rocketlist.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rocketlist.ai/terms
created: '2026-11-23'
description: Rocketlist is an AI‑powered job matching platform that connects candidates with startup and tech company opportunities. Founded in early 2025 in Lisbon, the service uses machine learning to rank jobs against user profiles based on skills, experience, location and preferences. It operates from Germany, offers a free tier, and emphasizes data privacy under GDPR.
image: https://rocketlist.ai/opengraph-image?ab1ac4ea305406f7
layout: provider
modified: '2026-11-23'
name: Rocketlist
nav: Providers
network: true
overview: 'Rocketlist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Companies API, Headline Stats API, Health API, and 3 more. Tagged areas include Company, Artificial Intelligence, Job Matching, Startups, and Recruiting.


  The Rocketlist catalog on APIs.io includes 1 Spectral governance ruleset.


  Rocketlist''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Rocketlist API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: rocketlist-ai-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Rocketlist Domain Security
  slug: rocketlist-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rocketlist-ai
tags:
- Company
- Artificial Intelligence
- Job Matching
- Startups
- Recruiting
website: https://rocketlist.ai/
---
