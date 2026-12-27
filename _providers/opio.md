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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.opio.fi/security
- group: other
  href: https://artifacts.apis.io/opio/hosts/opio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opio-hosts.yml
- group: other
  href: https://artifacts.apis.io/opio/vendors/opio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opio/security/opio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opio/security/opio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opio.fi
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opio.fi/privacy-notice
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.opio.fi/privacy-notice
- group: other
  title: ''
  type: DataResidency
  url: https://www.opio.fi/security
coverage:
  checked: '2026-12-23'
  detail: Opio's site (www.opio.fi) is a Webflow marketing site for its AI due-diligence product with only Product, Security, Company, Customers, Privacy Notice and a Book-a-demo form; it links no docs, developer portal, API reference or GitHub org, serves no llms.txt or spec, and api./docs./app.opio.fi do not resolve.
  evidence:
  - status: 200
    url: https://www.opio.fi/
  - status: 200
    url: https://www.opio.fi/product
  - status: 404
    url: https://www.opio.fi/llms.txt
  - status: 404
    url: https://www.opio.fi/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Opio (OPIO, a French company registered in Paris) builds an AI platform for transaction services and financial due diligence: specialised agents read a deal dataroom and the general ledger, prepare the databook, and suggest EBITDA and net debt adjustments with supporting evidence, deployed in a customer-chosen Azure region with Microsoft Entra ID sign-in. Backed by Seedcamp. Opio publishes no public API or developer program; access is by demo request.'
image: https://cdn.prod.website-files.com/695d28862a456a378b80b060/6aa973eedc279d35460da908_graph.png
layout: provider
modified: '2026-12-23'
name: Opio
nav: Providers
network: true
overview: Opio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Transaction Services, Finance, Security, and Workflows.
plans:
- name: Opio Plans Pricing
  plan_count: 0
  slug: opio-plans-pricing
random_paper: 39
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opio Domain Security
  slug: opio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Opio Trust Center
  slug: opio-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: opio
tags:
- Artificial Intelligence
- Transaction Services
- Finance
- Security
- Workflows
website: https://opio.fi
---
