---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: open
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public remote MCP server (Streamable HTTP, JSON-RPC 2.0) with educational reference tools: calculate_iq_percentile returns the theoretical cumulative percentile for a whole-number score from 55 to 160'
  name: IQInsight MCP Server
  slug: iqinsight-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/iqinsight-io/rate-limits/iqinsight-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iqinsight-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/iqinsight-io/plans/iqinsight-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iqinsight-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/iqinsight-io/conventions/iqinsight-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iqinsight-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/iqinsight-io/authentication/iqinsight-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iqinsight-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/iqinsight-io/llms/iqinsight-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iqinsight-io-llms.txt
- group: build
  href: https://artifacts.apis.io/iqinsight-io/mcp/iqinsight-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/iqinsight-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/iqinsight-io/hosts/iqinsight-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iqinsight-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/iqinsight-io/vendors/iqinsight-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/iqinsight-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iqinsight-io/security/iqinsight-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iqinsight-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iqinsight.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://iqinsight.io/developers/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://iqinsight.io/developers/mcp
- group: operate
  title: ''
  type: Support
  url: https://iqinsight.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://iqinsight.io/sample
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iqinsight.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iqinsight.io/privacy-policy
created: '2026-12-25'
description: IQInsight (iqinsight.io) runs a free 40-question, 25-minute online reasoning exercise across spatial, numerical, logical and applied reasoning, returning an estimated IQ, theoretical percentile and four-area breakdown without an account, with an optional one-time paid report package. For developers and AI assistants it operates a public, keyless remote MCP server (Streamable HTTP) that calculates theoretical IQ percentiles on a fixed mean-100/SD-15 reference curve and explains score guides with their limitations. IQInsight states its estimates are provisional and not clinical IQ measurements.
image: https://iqinsight.io/brand/og.png
layout: provider
mcp_servers:
- description: Official remote Streamable HTTP MCP server with two public educational reference tools (theoretical IQ percentile and score explanation). No account or API key; stateless; no access to personal assess
  name: IQInsight MCP server
  slug: io-iqinsight-iqinsight
modified: '2026-12-25'
name: IQInsight
nav: Providers
network: true
overview: 'IQInsight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IQ Testing, Assessment, Education, and MCP.


  IQInsight''s developer surface includes authentication, documentation, support, pricing, and 12 more developer resources.'
plans:
- name: IQInsight Plans Pricing
  plan_count: 2
  slug: iqinsight-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: IQInsight Rate Limits
  slug: iqinsight-io-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 25.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.99
  coverage:
    artifact_dirs: 12
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: IQInsight Authentication
  slug: iqinsight-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: IQInsight Domain Security
  slug: iqinsight-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iqinsight-io
tags:
- Company
- IQ Testing
- Assessment
- Education
- MCP
- Psychometrics
- Consumer
website: https://iqinsight.io/
---
