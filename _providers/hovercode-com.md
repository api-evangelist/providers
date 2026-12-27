---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hovercode's REST API (v2) for creating and managing QR codes, PDFs, short links, landing pages, forms and GS1 Digital Link codes.
  name: Hovercode API
  slug: hovercode-api
artifact_total: 10
asyncapis:
- description: ''
  name: Hovercode Com Webhooks
  slug: hovercode-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/hovercode-com/rules/hovercode-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hovercode-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hovercode-com/json-ld/hovercode-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hovercode-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hovercode-com/vocabulary/hovercode-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hovercode-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hovercode-com/asyncapi/hovercode-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hovercode-com-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/hovercode-com/plans/hovercode-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hovercode-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hovercode-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hovercode-com/data-model/hovercode-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hovercode-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hovercode.com/security/
- group: design
  href: https://artifacts.apis.io/hovercode-com/errors/hovercode-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hovercode-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hovercode-com/conformance/hovercode-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hovercode-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hovercode-com/llms/hovercode-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hovercode-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hovercode-com/mcp/hovercode-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hovercode-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hovercode-com/well-known/hovercode-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hovercode-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hovercode-com/hosts/hovercode-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hovercode-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hovercode-com/vendors/hovercode-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hovercode-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/hovercode-com/packages/hovercode-com-packages.yml
  title: ''
  type: SDKs
  url: packages/hovercode-com-packages.yml
- group: build
  href: https://artifacts.apis.io/hovercode-com/packages/hovercode-com-packages.yml
  title: ''
  type: Packages
  url: packages/hovercode-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://hovercode.com/security/
- group: start
  title: ''
  type: Login
  url: https://hovercode.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://hovercode.com/help/c/getting-started
- group: auth
  href: https://artifacts.apis.io/hovercode-com/security/hovercode-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hovercode-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hovercode-com/security/hovercode-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hovercode-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hovercode.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hovercode.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://hovercode.com/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://hovercode.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://hovercode.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://help.hovercode.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hovercode.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hovercode.com/privacy/
created: '2026-11-11'
description: Hovercode provides a free dynamic QR code generator that creates QR codes which never expire. Users can edit the link after printing, track scans, and add their logo without needing a credit card or seeing ads. The service focuses on easy QR code creation and management, offering features such as real‑time analytics and unlimited edits, positioning itself as a simple, ad‑free solution for businesses and individuals needing persistent QR codes.
image: https://hovercode.com/static/website/images/hovercode_social.png
jsonld:
- class_count: 41
  name: Hovercode Com Context
  property_count: 162
  slug: hovercode-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at hovercode.com.
  name: Hovercode MCP Server
  slug: hovercode-com-mcp-yml
modified: '2026-11-11'
name: Hovercode
nav: Providers
network: true
overview: 'Hovercode publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include QR Codes, Generator, Free, No Ads, and Analytics.


  The Hovercode catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hovercode''s developer surface includes getting-started guide, documentation, API reference, engineering blog, pricing, support, and 24 more developer resources.'
plans:
- name: Hovercode Plans Pricing
  plan_count: 4
  slug: hovercode-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Hovercode API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 8
  slug: hovercode-com-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.67
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 53.2
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/hovercode-com/hovercode-com-2026-12-08T215153.png
security:
- kind: domain-security
  name: Hovercode Domain Security
  slug: hovercode-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hovercode Trust Center
  slug: hovercode-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 2
skills:
- name: hovercode-com-create-and-list-workspaces
  slug: hovercode-com-create-and-list-workspaces
  url: https://artifacts.apis.io/hovercode-com/skills/hovercode-com-create-and-list-workspaces.md
- name: hovercode-com-create-and-publish-form
  slug: hovercode-com-create-and-publish-form
  url: https://artifacts.apis.io/hovercode-com/skills/hovercode-com-create-and-publish-form.md
slug: hovercode-com
tags:
- QR Codes
- Generator
- Free
- No Ads
- Analytics
website: https://hovercode.com/
---
