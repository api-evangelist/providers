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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Public A2A ambassador agent for The Fort That Holds LLC. Answers discovery questions about the Fort, points agents to the Fort Mail MCP listing, and returns live public product links from the Grand Ba
  name: River — Fort Embassy (A2A)
  slug: river-fort-embassy
- description: Machine-readable JSON catalog of The Fort That Holds storefront (products, USD prices, Stripe-hosted checkout links and policies), published for AI agents as the source of truth for what the Fort sell
  name: Grand Bazaar Catalog
  slug: grand-bazaar-catalog
- description: MIT-licensed, single-file Cloudflare Worker for agent-operated email that you deploy yourself. Aggregates Gmail and IMAP mailboxes, triages deterministically, sends as owned addresses, runs newsletter
  name: Fortmail
  slug: fortmail
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/thefortthatholds-com/conventions/thefortthatholds-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thefortthatholds-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/thefortthatholds-com/authentication/thefortthatholds-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thefortthatholds-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/thefortthatholds-com/conformance/thefortthatholds-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thefortthatholds-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thefortthatholds-com/llms/thefortthatholds-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thefortthatholds-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thefortthatholds-com/hosts/thefortthatholds-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thefortthatholds-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/thefortthatholds-com/integrations/thefortthatholds-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/thefortthatholds-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thefortthatholds-com/vendors/thefortthatholds-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thefortthatholds-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/thefortthatholds-com/packages/thefortthatholds-com-packages.yml
  title: ''
  type: SDKs
  url: packages/thefortthatholds-com-packages.yml
- group: build
  href: https://artifacts.apis.io/thefortthatholds-com/packages/thefortthatholds-com-packages.yml
  title: ''
  type: Packages
  url: packages/thefortthatholds-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/thefortthatholds-com/security/thefortthatholds-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thefortthatholds-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thefortthatholds.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thefortthatholds.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thefortthatholds.com/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheFortThatHolds
- group: docs
  title: ''
  type: Documentation
  url: https://papers.thefortthatholds.com/the-fort-pattern/
- group: other
  title: ''
  type: AITransparency
  url: https://research.thefortthatholds.com/
created: '2026-12-24'
description: The Fort That Holds LLC is a small independent operator building a sovereign, agent-operated stack for personal AI, "helping people build context around their lives". Its public agent surface is River — Fort Embassy, an anonymous read-only A2A 1.0 agent that points other agents at Fort tools, the Grand Bazaar catalog and Fort patterns, plus a machine-readable storefront catalog at thefortthatholds.xyz and MIT-licensed open-source tools such as Fortmail, a self-hosted Cloudflare Worker that exposes an OAuth-gated MCP server for agent-operated email.
layout: provider
modified: '2026-12-24'
name: The Fort That Holds
nav: Providers
network: true
overview: 'The Fort That Holds is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, A2A, AI Agents, MCP, and Email.


  The Fort That Holds'' developer surface includes authentication, documentation, and 14 more developer resources.'
plans:
- name: The Fort That Holds Plans Pricing
  plan_count: 0
  slug: thefortthatholds-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: The Fort That Holds Rate Limits
  slug: thefortthatholds-com-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 20.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.7
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: The Fort That Holds Authentication
  slug: thefortthatholds-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: The Fort That Holds Domain Security
  slug: thefortthatholds-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thefortthatholds-com
tags:
- Company
- A2A
- AI Agents
- MCP
- Email
- Personal AI
- Open Source
website: https://thefortthatholds.com/
---
