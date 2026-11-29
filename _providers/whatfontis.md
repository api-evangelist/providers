---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://www.whatfontis.com
  baseurl_source: declared
  description: 'Identify fonts from an image: submit an image URL or a Base64-encoded image and get back up to 20 of the most similar commercial and free fonts. Contract generated from the public documentation by API'
  name: WhatFontIS API
  slug: whatfontis-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/whatfontis/rate-limits/whatfontis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whatfontis-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/whatfontis/hosts/whatfontis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatfontis-hosts.yml
- group: other
  href: https://artifacts.apis.io/whatfontis/vendors/whatfontis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whatfontis-vendors.yml
- group: build
  href: https://artifacts.apis.io/whatfontis/packages/whatfontis-packages.yml
  title: ''
  type: SDKs
  url: packages/whatfontis-packages.yml
- group: build
  href: https://artifacts.apis.io/whatfontis/packages/whatfontis-packages.yml
  title: ''
  type: Packages
  url: packages/whatfontis-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whatfontis.com/terms.html
- group: start
  title: ''
  type: GettingStarted
  url: https://whatfontis.com/getting-started.html
- group: auth
  href: https://artifacts.apis.io/whatfontis/security/whatfontis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatfontis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatfontis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.whatfontis.com/API-identify-fonts-from-image.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whatfontis
- group: docs
  title: ''
  type: APIReference
  url: https://www.whatfontis.com/API-identify-fonts-from-image.html
- group: commercial
  href: https://artifacts.apis.io/whatfontis/terms/whatfontis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whatfontis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whatfontis/eligibility/whatfontis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/whatfontis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/whatfontis/ai-preferences/whatfontis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/whatfontis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/whatfontis/data-license/whatfontis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whatfontis-data-license.yml
- group: agent
  href: https://artifacts.apis.io/whatfontis/mcp/whatfontis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whatfontis-mcp.yml
coverage:
  checked: '2026-10-08'
  detail: The provider only offers HTML documentation with no machine‑readable OpenAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://www.whatfontis.com/API-identify-fonts-from-image.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: WhatFontIS provides an AI‑powered font identification service that lets users upload an image and receive matching typefaces from a database of over 1.2 million fonts, both commercial and free. The platform offers tools such as a font analyzer, similar‑font suggestions, font pairing generator, and web‑font generation, targeting designers, developers, and typographers. Users can sign up for free or upgrade to a PRO membership for additional features and higher usage limits.
layout: provider
mcp_servers:
- description: WhatFontIs publishes an official local MCP server, the npm package @whatfontis/mcp (source at github.com/whatfontis/wfi-mcp), launched with `npx -y @whatfontis/mcp` over stdio. It has no remote endpoi
  name: WhatFontIs MCP Server manifest
  slug: whatfontis
modified: '2026-10-08'
name: WhatFontIS
nav: Providers
network: true
overview: 'WhatFontIS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Font Identification, Artificial Intelligence, Design Tools, and Typography.


  WhatFontIS''s developer surface includes getting-started guide, documentation, API reference, and 14 more developer resources.'
random_paper: 3
rate_limits:
- limit_count: 1
  name: WhatFontIS Rate Limits
  slug: whatfontis-rate-limits
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 15.1
      score: 3.6
      weight: 0.15
    base: 23.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.2
  coverage:
    artifact_dirs: 19
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.9
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 14.8
    developer_ergonomics: 35.7
    discoverability: 61.7
    operational_transparency: 23.8
  previous_composite: 17.3
  provenance:
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/whatfontis/whatfontis-2026-11-03T150145.png
security:
- kind: domain-security
  name: WhatFontIS Domain Security
  slug: whatfontis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whatfontis
tags:
- Company
- Font Identification
- Artificial Intelligence
- Design Tools
- Typography
website: https://whatfontis.com/
---
