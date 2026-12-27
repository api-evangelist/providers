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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://choruskeepsake.com/api
  baseurl_source: declared
  description: API for creating and managing Chorus Keepsake books.
  name: Chorus API
  slug: chorus-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/choruskeepsake-com/conformance/choruskeepsake-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/choruskeepsake-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/choruskeepsake-com/llms/choruskeepsake-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/choruskeepsake-com-llms.txt
- group: build
  href: https://artifacts.apis.io/choruskeepsake-com/mcp/choruskeepsake-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/choruskeepsake-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/choruskeepsake-com/mcp/choruskeepsake-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/choruskeepsake-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/choruskeepsake-com/well-known/choruskeepsake-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/choruskeepsake-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/choruskeepsake-com/hosts/choruskeepsake-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/choruskeepsake-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/choruskeepsake-com/vendors/choruskeepsake-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/choruskeepsake-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://choruskeepsake.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://choruskeepsake.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://choruskeepsake.com/guides/how-to-save-someones-voice/
- group: company
  title: ''
  type: Blog
  url: https://choruskeepsake.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://choruskeepsake.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/choruskeepsake-com/security/choruskeepsake-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/choruskeepsake-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://choruskeepsake.com/
- group: commercial
  href: https://artifacts.apis.io/choruskeepsake-com/terms/choruskeepsake-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/choruskeepsake-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/choruskeepsake-com/privacy/choruskeepsake-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/choruskeepsake-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/choruskeepsake-com/eligibility/choruskeepsake-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/choruskeepsake-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/choruskeepsake-com/ai-preferences/choruskeepsake-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/choruskeepsake-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/choruskeepsake-com/data-license/choruskeepsake-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/choruskeepsake-com-data-license.yml
created: '2026-11-03'
description: Chorus Keepsake offers a platform that lets users collect voice, video, text, and photo memories into a physical book. Gathering stories is free, and the service provides a simple way to record messages for birthdays, weddings, new babies, or in memory of loved ones. The company emphasizes easy sharing and preserving cherished moments in a tangible format.
image: https://choruskeepsake.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at choruskeepsake.com.
  name: Chorus Keepsake MCP Server
  slug: choruskeepsake-com-mcp-yml
modified: '2026-11-03'
name: Chorus Keepsake
nav: Providers
network: true
overview: 'Chorus Keepsake is listed with 1 API on the [APIs.io](https://apis.io/) network: Chorus API. Tagged areas include Company, Memories, Gifts, Photo Book, and Voice.


  Chorus Keepsake''s developer surface includes documentation, engineering blog, API reference, and 16 more developer resources.'
random_paper: 25
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 28.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.12
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 41.1
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/choruskeepsake-com/choruskeepsake-com-2026-12-08T200007.png
security:
- kind: domain-security
  name: Chorus Keepsake Domain Security
  slug: choruskeepsake-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: choruskeepsake-com
tags:
- Company
- Memories
- Gifts
- Photo Book
- Voice
- Video
website: https://choruskeepsake.com/
---
