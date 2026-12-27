---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ventura/security/ventura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ventura-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ventura/conformance/ventura-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ventura-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ventura/conformance/ventura-conformance.yml
  title: ''
  type: Compliance
  url: conformance/ventura-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/ventura/plans/ventura-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ventura-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ventura/llms/ventura-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ventura-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.ventura.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ventura.ai/privacy-policy
- group: operate
  title: ''
  type: ContactPage
  url: https://ventura.ai/#contact
- group: operate
  title: ''
  type: Contact
  url: mailto:support@ventura.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getventura
- group: company
  title: ''
  type: Investors
  url: https://www.ycombinator.com/companies/ventura
- group: other
  href: https://artifacts.apis.io/ventura/privacy/ventura-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ventura-privacy-policy.yml
coverage:
  checked: '2026-08-14'
  detail: 'Ventura sells a hosted AI application that its own team wires into a customer''s ERP during onboarding, not a developer product: api.ventura.ai, docs.ventura.ai and developer.ventura.ai do not resolve in DNS, the marketing site''s sitemap lists only the homepage and the privacy policy, and the customer app at app.ventura.ai 307-redirects every path - including every /.well-known/* path - to /authenticate.'
  evidence:
  - status: 404
    url: https://ventura.ai/openapi.json
  - status: 404
    url: https://ventura.ai/.well-known/agent-card.json
  - status: 404
    url: https://ventura.ai/llms.txt
  - status: 200
    url: https://ventura.ai/sitemap.xml
  - status: 307
    url: https://app.ventura.ai/openapi.json
  - status: 404
    url: https://ventura.ai/pricing
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Ventura builds the AI workforce for distributors and manufacturers, starting with quoting and order entry. It reads inbound requests in any format - emails, PDFs, images, and phone calls - matches products against the customer''s catalog, drafts a quote or order for a sales rep to review and approve, and pushes the approved result into the customer''s ERP, with sales intelligence and a phone agent that transcribes rep calls and creates the resulting quote or order. Ventura plugs into the ERP and CRM a distributor already runs, follows the team''s documented procedures, and learns from every correction. Ventura (formerly Autola) is operated by Gradient Ascent Labs, Inc., a Y Combinator Winter 2026 company based in San Francisco founded by Swen Koller and Jack Collins. As of 2026-08-14 the company publishes a marketing website and a privacy policy only: no public API, developer portal, documentation, SDK, OpenAPI, MCP server, or agent card was found on any Ventura host, and the
  customer application at app.ventura.ai redirects every path to a login.'
image: https://bookface-images.s3.amazonaws.com/small_logos/da34d67bc7bfb583fad0d2c587e602fbe787b210.png
layout: provider
modified: '2026-08-14'
name: Ventura
nav: Providers
network: true
overview: Ventura is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Distributor, and Manufacturer.
plans:
- name: Ventura Plans Pricing
  plan_count: 0
  slug: ventura-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ventura/ventura-2026-09-02T165644.png
security:
- kind: domain-security
  name: Ventura Domain Security
  slug: ventura-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ventura
tags:
- Company
- Artificial Intelligence
- AI Agents
- Distributor
- Manufacturer
- Quoting
- Order Entry
- ERP
- Industrial
- Sales Automation
- Y Combinator
website: https://www.ventura.ai
---
