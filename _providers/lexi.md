---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getlexi.io/
- group: design
  href: https://artifacts.apis.io/lexi/conformance/lexi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lexi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lexi/llms/lexi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexi-llms.txt
- group: auth
  href: https://artifacts.apis.io/lexi/well-known/lexi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexi-security.txt
- group: auth
  href: https://artifacts.apis.io/lexi/well-known/lexi-getlexi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexi-getlexi-security.txt
- group: agent
  href: https://artifacts.apis.io/lexi/well-known/lexi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexi-well-known.yml
- group: other
  href: https://artifacts.apis.io/lexi/hosts/lexi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lexi-hosts.yml
- group: build
  href: https://artifacts.apis.io/lexi/integrations/lexi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lexi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lexi/vendors/lexi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lexi-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Getlexi
- group: auth
  href: https://artifacts.apis.io/lexi/security/lexi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lexi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lexi/security/lexi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lexi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lexi/security/lexi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getlexi.io/
- group: company
  title: ''
  type: About
  url: https://www.getlexi.io/about
- group: company
  title: ''
  type: Blog
  url: https://www.getlexi.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.getlexi.io/press
- group: company
  title: ''
  type: Careers
  url: https://www.getlexi.io/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.getlexi.io/contact
- group: learn
  title: ''
  type: Training
  url: https://academy.getlexi.io/
- group: start
  title: ''
  type: Login
  url: https://app.getlexi.io
- group: start
  title: ''
  type: TrustCenterPortal
  url: https://trust.getlexi.io/
- group: auth
  title: ''
  type: Security
  url: https://www.getlexi.io/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getlexi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getlexi.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getlexi/
- group: other
  title: ''
  type: X
  url: https://x.com/getlexi_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@getlexi_io
created: '2026-12-23'
description: Lexi (Lexi Pte. Ltd., Y Combinator F25) builds an AI operating system for legal work used by law firms and in-house legal teams. Its platform covers contract lifecycle management, playbook-led contract review, redlining, drafting, legal research chat with citation checking, tabular document review, translation, chronologies, meetings and workflow automation, delivered through a web app, mobile app, WhatsApp, a Chrome extension and a Microsoft Word add-in, with Microsoft and Google integrations. No public developer API or API documentation is published on getlexi.io.
image: https://www.getlexi.io/icon-192x192-v2.png
layout: provider
modified: '2026-12-23'
name: Lexi
nav: Providers
network: true
overview: 'Lexi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Artificial Intelligence, and Contract Management.


  Lexi''s developer surface includes engineering blog, training material, YouTube channel, and 25 more developer resources.'
plans:
- name: Lexi Plans Pricing
  plan_count: 0
  slug: lexi-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 17.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lexi Domain Security
  slug: lexi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lexi Vulnerability Disclosure
  slug: lexi-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Lexi Trust Center
  slug: lexi-trust-center
  summary_line: SOC 2, ISO 27001
slug: lexi
tags:
- Company
- Legal
- Legal Tech
- Artificial Intelligence
- Contract Management
- Document Review
- Y Combinator
website: https://www.getlexi.io/
---
