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
- group: other
  href: https://artifacts.apis.io/output-labs/hosts/output-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/output-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/output-labs/vendors/output-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/output-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/output-labs/security/output-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/output-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.outputlabs.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.outputlabs.ai/research
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.outputlabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outputlabs.ai/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.outputlabs.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.outputlabs.ai/collaborate
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.outputlabs.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: Output Labs is a frontier AI research lab whose site (outputlabs.ai) offers research posts and a Bonbon partnership form at /collaborate but no API docs, contract, SDK or MCP surface; /docs and /api return 404, and github.com/OutputLabs belongs to an unrelated nearshore software firm (output-labs.com).
  evidence:
  - status: 200
    url: https://www.outputlabs.ai/
  - status: 200
    url: https://www.outputlabs.ai/collaborate
  - status: 404
    url: https://www.outputlabs.ai/docs
  - status: 404
    url: https://www.outputlabs.ai/api
  - status: 404
    url: https://www.outputlabs.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Output Labs (Output Biosciences Inc., d/b/a Output Labs, New York) is a frontier AI research lab that builds Mechanistic Reasoning, AI that learns how and why complex systems work, and Bonbon, a vertical foundation model for biology with emergent capabilities in molecular interactions, protein binding and drug design. It publishes research but no public API, SDK or developer program; access to Bonbon is through a partnership form.
image: https://outputlabs.ai/og-labs.png
layout: provider
modified: '2026-12-23'
name: Output Labs
nav: Providers
network: true
overview: 'Output Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Biology, Drug Discovery, and Foundation Models.


  Output Labs'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.38
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Output Labs Domain Security
  slug: output-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: output-labs
tags:
- Company
- Artificial Intelligence
- Biology
- Drug Discovery
- Foundation Models
- Research
- Life Sciences
website: https://www.outputlabs.ai/
---
