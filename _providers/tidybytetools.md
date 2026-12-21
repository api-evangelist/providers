---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Tidy Byte Tools Agentic Access
  operation_count: 2
  slug: tidybytetools-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.tidybytetools.com
  baseurl_source: declared
  description: Pure-compute HTTP endpoints that repair, convert, format and validate text and data; anonymous use allowed under a daily cap, free keys raise it. Also served as a remote MCP server at https://api.tidy
  name: Tidy Byte Tools API
  slug: tidy-byte-tools-api
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: Public Tidy Byte Tools actors (e.g. PDF table extraction) called through the Apify run-sync API with an Apify token; described by an OpenAPI the provider publishes on its own site.
  name: Tidy Byte Tools Apify Actors
  slug: tidy-byte-tools-apify-actors
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/tidybytetools/security/tidybytetools-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tidybytetools-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/tidybytetools/rate-limits/tidybytetools-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tidybytetools-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tidybytetools/plans/tidybytetools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tidybytetools-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tidybytetools/vocabulary/tidybytetools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tidybytetools-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tidybytetools/llms/tidybytetools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tidybytetools-llms.txt
- group: build
  href: https://artifacts.apis.io/tidybytetools/mcp/tidybytetools-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tidybytetools-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/tidybytetools/well-known/tidybytetools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tidybytetools-security.txt
- group: agent
  href: https://artifacts.apis.io/tidybytetools/well-known/tidybytetools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tidybytetools-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tidybytetools/agentic-access/tidybytetools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tidybytetools-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tidybytetools/rules/tidybytetools-rules.yml
  title: ''
  type: Spectral
  url: rules/tidybytetools-rules.yml
- group: agent
  href: https://artifacts.apis.io/tidybytetools/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tidybytetools/errors/tidybytetools-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tidybytetools-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tidybytetools/conformance/tidybytetools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tidybytetools-conformance.yml
- group: other
  href: https://artifacts.apis.io/tidybytetools/hosts/tidybytetools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tidybytetools-hosts.yml
- group: other
  href: https://artifacts.apis.io/tidybytetools/vendors/tidybytetools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tidybytetools-vendors.yml
- group: build
  href: https://artifacts.apis.io/tidybytetools/packages/tidybytetools-packages.yml
  title: ''
  type: SDKs
  url: packages/tidybytetools-packages.yml
- group: build
  href: https://artifacts.apis.io/tidybytetools/packages/tidybytetools-packages.yml
  title: ''
  type: Packages
  url: packages/tidybytetools-packages.yml
- group: auth
  href: https://artifacts.apis.io/tidybytetools/security/tidybytetools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tidybytetools-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tidybytetools/authentication/tidybytetools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tidybytetools-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tidybytetools.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tidybytetools.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://api.tidybytetools.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://tidybytetools.com/connect/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tidybytetools
- group: commercial
  title: ''
  type: Pricing
  url: https://api.tidybytetools.com/pricing
- group: other
  title: ''
  type: APIsJSON
  url: https://api.tidybytetools.com/apis.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tidybytetools/agent-safety-lite
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tidybytetools/agent-cost-saver
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tidybytetools/n8n-lint
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tidybytetools/anti-slop-rules
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tidybytetools/json-repair-skill
created: '2026-11-18'
description: Tidy Byte Tools makes small developer tools that clean up messy data. Its Worker API at api.tidybytetools.com offers pure-compute HTTP endpoints for JSON repair and formatting, Base64, hashing, Markdown chunking, text diffs, YAML/JSON and XML/JSON conversion, HTML sanitising, date normalisation, URL and Unicode handling, ID generation, JWT decoding, cron parsing, GTIN checksums, SQL formatting and unit conversion, also exposed as a remote MCP server. Anonymous use is free under a daily cap and a free self-serve key raises it; paid per-call billing is planned, and heavier jobs run as paid Apify actors such as PDF table extraction.
layout: provider
mcp_servers:
- description: ''
  name: Tidy Byte Tools MCP Server
  slug: mcp
modified: '2026-12-03'
name: Tidy Byte Tools
nav: Providers
network: true
overview: 'Tidy Byte Tools publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Apify Actors, and 1 more. Tagged areas include Developer Tools, Data Cleanup, Data Transformation, Free, and MCP.


  The Tidy Byte Tools catalog on APIs.io includes 1 Spectral governance ruleset.


  Tidy Byte Tools'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 26 more developer resources.'
plans:
- name: Tidy Byte Tools Plans Pricing
  plan_count: 3
  slug: tidybytetools-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Tidy Byte Tools Rate Limits
  slug: tidybytetools-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Tidy Byte Tools API Rules
  rule_count: 43
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 4
  slug: tidybytetools-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 24.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 54.1
    developer_ergonomics: 48.3
    discoverability: 88.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tidy Byte Tools Authentication
  slug: tidybytetools-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Tidy Byte Tools Domain Security
  slug: tidybytetools-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tidy Byte Tools Vulnerability Disclosure
  slug: tidybytetools-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: tidybytetools-create-key-and-probe-auth
  slug: tidybytetools-create-key-and-probe-auth
slug: tidybytetools
tags:
- Developer Tools
- Data Cleanup
- Data Transformation
- Free
- MCP
- Edge Computing
website: https://tidybytetools.com/
---
