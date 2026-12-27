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
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server for the SPM.FUN civilian online store, implementing the Universal Commerce Protocol: catalog search and product lookup, carts, checkout, order lookup, store locations and store Q&A. '
  name: SPM.FUN Storefront MCP (Universal Commerce Protocol)
  slug: spm-fun-storefront-mcp
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/super-powers-mobility-spm/conventions/super-powers-mobility-spm-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/super-powers-mobility-spm-conventions.yml
- group: design
  href: https://artifacts.apis.io/super-powers-mobility-spm/conventions/super-powers-mobility-spm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/super-powers-mobility-spm-conventions.yml
- group: design
  href: https://artifacts.apis.io/super-powers-mobility-spm/conformance/super-powers-mobility-spm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/super-powers-mobility-spm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/super-powers-mobility-spm/well-known/super-powers-mobility-spm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/super-powers-mobility-spm-well-known.yml
- group: other
  href: https://artifacts.apis.io/super-powers-mobility-spm/hosts/super-powers-mobility-spm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/super-powers-mobility-spm-hosts.yml
- group: build
  href: https://artifacts.apis.io/super-powers-mobility-spm/integrations/super-powers-mobility-spm-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/super-powers-mobility-spm-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/super-powers-mobility-spm/vendors/super-powers-mobility-spm-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/super-powers-mobility-spm-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://spm.us
- group: auth
  href: https://artifacts.apis.io/super-powers-mobility-spm/security/super-powers-mobility-spm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/super-powers-mobility-spm-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spm.us/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spm.fun/policies/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://spm.fun/pages/blogs
- group: operate
  title: ''
  type: Support
  url: https://spm.fun/pages/contact
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@SuperPowersMobility
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://spm.us/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://spm.us/privacy
created: '2026-12-23'
description: Super Powers Mobility (SPM; legal name Super Powers Mobility Inc), a Pittsburgh company backed by Y Combinator, designs and manufactures high-performance battery packs, power export systems and electric vehicle kits for government, defense and commercial customers, selling off-the-shelf Power Export Kits (PEK) and Electric Vehicle Kits (EVK) plus custom development of packs and complete vehicles through SPM.US. Its civilian storefront, SPM.FUN, runs on Shopify and exposes a public Universal Commerce Protocol (UCP) MCP endpoint that agents can use to search products, build carts and checkouts, and look up orders.
image: https://spm.us/images/hero-wide.webp
layout: provider
mcp_servers:
- description: Remote MCP server at spm.fun over streamable HTTP; 16 tools listed.
  name: Super Powers Mobility SPM.FUN storefront MCP (Universal Commerce Protocol)
  slug: universal-commerce
modified: '2026-12-24'
name: Super Powers Mobility
nav: Providers
network: true
overview: 'Super Powers Mobility is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Battery Packs, Power Export Systems, Electric Vehicle Kits, Defense, and Government.


  Super Powers Mobility''s developer surface includes engineering blog, support, YouTube channel, and 13 more developer resources.'
plans:
- name: Super Powers Mobility Plans Pricing
  plan_count: 0
  slug: super-powers-mobility-spm-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Super Powers Mobility Rate Limits
  slug: super-powers-mobility-spm-rate-limits
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 13.3
      score: 22.8
      weight: 0.15
    base: 15.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Super Powers Mobility Domain Security
  slug: super-powers-mobility-spm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: super-powers-mobility-spm
tags:
- Battery Packs
- Power Export Systems
- Electric Vehicle Kits
- Defense
- Government
- Custom Development
- Commercial
- MCP
- Universal Commerce Protocol
- E-Commerce
website: https://spm.us
---
