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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/unified-office/llms/unified-office-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unified-office-llms.txt
- group: other
  href: https://artifacts.apis.io/unified-office/hosts/unified-office-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unified-office-hosts.yml
- group: build
  href: https://artifacts.apis.io/unified-office/integrations/unified-office-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unified-office-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/unified-office/security/unified-office-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unified-office-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unifiedoffice.com/
- group: company
  title: ''
  type: Blog
  url: https://unifiedoffice.com/latestnews
- group: operate
  title: ''
  type: Support
  url: https://unifiedoffice.com/contact-2
- group: operate
  title: ''
  type: FAQ
  url: https://unifiedoffice.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unifiedoffice.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unifiedoffice.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unified-office-inc
- group: other
  title: ''
  type: X
  url: https://twitter.com/Unified_Office
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-24'
  detail: unifiedoffice.com is a WordPress marketing site with no developer, API or integration pages in its navigation or sitemap; its only machine-readable surface is the stock WordPress/AIOSEO /wp-json/ CMS index, and contract probes on unifiedoffice.com and api.unifiedoffice.com found no OpenAPI, AsyncAPI, GraphQL or MCP.
  evidence:
  - status: 200
    url: https://unifiedoffice.com/
  - status: 200
    url: https://unifiedoffice.com/partners
  - status: 200
    url: https://unifiedoffice.com/wp-sitemap.xml
  - status: 200
    url: https://unifiedoffice.com/wp-json/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Unified Office, Inc. provides AI-powered business communications, cloud VoIP and business analytics to improve customer service, drive revenue and operational efficiency. Its products include Total Connect Now, EngageIQ, EZCreateIQ, a Call Flow Builder, the Visual Performance Suite, Summary Action Reports, a Hospitality Concierge Platform, IoT monitoring and AI apps and agents, aimed at auto dealers, dental groups, hotels and restaurants. No public developer API, documentation or developer portal was found on its site; the record originated from a Nasdaq Private Market listing.
image: https://unifiedoffice.com/wp-content/uploads/2023/02/unified-office-logo-col-H-1920w.webp
layout: provider
modified: '2026-12-24'
name: Unified Office
nav: Providers
network: true
overview: 'Unified Office is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Communications, Cloud VoIP, Unified Communications, and Artificial Intelligence.


  Unified Office''s developer surface includes engineering blog, support, FAQ, and 10 more developer resources.'
plans:
- name: Unified Office Plans Pricing
  plan_count: 0
  slug: unified-office-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Unified Office Rate Limits
  slug: unified-office-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.02
      facet: regulatory
      mean: 20.4
      score: 6.9
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unified Office Domain Security
  slug: unified-office-domain-security
  summary_line: TLSv1.3 · DMARC
slug: unified-office
tags:
- Company
- Business Communications
- Cloud VoIP
- Unified Communications
- Artificial Intelligence
- Business Analytics
- Telecommunications
website: https://unifiedoffice.com/
---
