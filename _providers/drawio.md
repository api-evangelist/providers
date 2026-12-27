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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/drawio/llms/drawio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drawio-llms.txt
- group: other
  href: https://artifacts.apis.io/drawio/hosts/drawio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drawio-hosts.yml
- group: other
  href: https://artifacts.apis.io/drawio/vendors/drawio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/drawio-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.drawio.com/trust/
- group: docs
  title: ''
  type: APIReference
  url: https://www.drawio.com/docs/reference/
- group: auth
  href: https://artifacts.apis.io/drawio/security/drawio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drawio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drawio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.drawio.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.drawio.com/docs/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.drawio.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.drawio.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drawio.com/trust/terms-of-use/
coverage:
  checked: '2026-10-26'
  detail: Documentation is provided as HTML pages without a machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specification.
  evidence:
  - status: 200
    url: https://www.drawio.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: draw.io provides a security‑first diagramming platform for teams and individuals, offering both online and desktop editors that store data wherever users choose. The tool supports real‑time collaboration, integrates with Google Drive, Microsoft OneDrive, Atlassian Confluence, GitHub, Notion, and many other services. It is Apache‑2.0 licensed, independent, and not VC‑funded, emphasizing privacy by never accessing user files. Over 100 million users have used draw.io since 2005, and the service is available without sign‑up or payment.
image: https://www.drawio.com/img/blog/drawio-social-card.png
layout: provider
modified: '2026-10-26'
name: draw.io
nav: Providers
network: true
overview: 'draw.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Diagramming, Collaboration, Open Source, Privacy, and Integration.


  draw.io''s developer surface includes API reference, documentation, getting-started guide, engineering blog, support, and 7 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/drawio/drawio-2026-11-03T131020.png
security:
- kind: domain-security
  name: draw.io Domain Security
  slug: drawio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: drawio
tags:
- Diagramming
- Collaboration
- Open Source
- Privacy
- Integration
- Cloud
website: https://drawio.com/
---
