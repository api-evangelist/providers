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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/veracyte/mcp/veracyte-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/veracyte-mcp.yml
- group: agent
  href: https://artifacts.apis.io/veracyte/well-known/veracyte-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veracyte-well-known.yml
- group: other
  href: https://artifacts.apis.io/veracyte/hosts/veracyte-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veracyte-hosts.yml
- group: other
  href: https://artifacts.apis.io/veracyte/vendors/veracyte-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veracyte-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.veracyte.com/company/leadership/
- group: company
  title: ''
  type: Website
  url: https://www.veracyte.com/
- group: auth
  href: https://artifacts.apis.io/veracyte/security/veracyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veracyte-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.veracyte.com/company/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.veracyte.com/company/news/
- group: operate
  title: ''
  type: Support
  url: https://www.veracyte.com/company/contact/
- group: start
  title: ''
  type: Login
  url: https://www.veracyte.com/portal/
- group: company
  title: ''
  type: Careers
  url: https://www.veracyte.com/company/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veracyte.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veracyte.com/legal/privacy-notice/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.veracyte.com/legal/privacy-notice/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.veracyte.com/legal/privacy-notice/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/veracyte
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Veracyte/videos
created: '2026-12-24'
description: Veracyte, Inc. is a cancer diagnostics company that develops and runs genomic tests from its own laboratories, including the Afirma thyroid nodule test, Decipher prostate and bladder classifiers, the Prosigna breast cancer recurrence test and TrueMRD minimal residual disease monitoring, built on the Veracyte Diagnostics Platform. Providers order tests and retrieve reports through login-only online ordering portals; the company publishes no public developer API.
image: https://www.veracyte.com/wp-content/uploads/2026/03/veracyte_og_general-scaled.webp
layout: provider
mcp_servers:
- description: The www.veracyte.com WordPress site advertises an OAuth-protected MCP resource through its RFC 9728 protected-resource metadata (resource https://www.veracyte.com/wp-json/mcp/mcp-oauth-server, scope "
  name: Veracyte MCP server (website)
  slug: veracyte-mcp-server-website
modified: '2026-12-24'
name: Veracyte
nav: Providers
network: true
overview: 'Veracyte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Diagnostics, Genomics, and Cancer.


  Veracyte''s developer surface includes engineering blog, support, YouTube channel, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 12.1
      score: 17.3
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.22
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.0
    operational_transparency: 0.0
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Veracyte Domain Security
  slug: veracyte-domain-security
  summary_line: TLSv1.3 · DMARC
slug: veracyte
tags:
- Company
- Healthcare
- Diagnostics
- Genomics
- Cancer
- Life Sciences
website: https://www.veracyte.com/
---
