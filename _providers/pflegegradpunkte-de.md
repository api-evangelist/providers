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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pflegegradpunkte-de/llms/pflegegradpunkte-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pflegegradpunkte-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/pflegegradpunkte-de/mcp/pflegegradpunkte-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pflegegradpunkte-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/pflegegradpunkte-de/hosts/pflegegradpunkte-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pflegegradpunkte-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pflegegradpunkte-de/security/pflegegradpunkte-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pflegegradpunkte-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pflegegradpunkte.de/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pflegegradpunkte.de/datenschutz.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pflegegradpunkte.de/agb.html
- group: operate
  title: ''
  type: Support
  url: https://pflegegradpunkte.de/impressum.html
coverage:
  checked: '2026-11-21'
  detail: No public documentation host or machine‑readable spec was found on the provider’s site.
  evidence:
  - status: 200
    url: https://pflegegradpunkte.de/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Pflegegradpunkte is a German online advisory service offering calculators, diaries, and guidance for determining Pflegegrad (care level) points. It provides tools for assessing eligibility, filing appeals, and understanding benefits, targeting individuals, families, and care providers. The site is run by Rainer Lang from Ellwangen and includes free calculators, templates, and links to service providers, with clear disclosures about advertising and data handling.
image: https://pflegegradpunkte.de/og/index.png
layout: provider
mcp_servers:
- description: Remote MCP server at pflegegradpunkte.de.
  name: Pflegegradpunkte MCP Server
  slug: pflegegradpunkte-de-mcp-yml
modified: '2026-11-20'
name: Pflegegradpunkte
nav: Providers
network: true
overview: 'Pflegegradpunkte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Care, German, Health, Calculator, and Advisory.


  Pflegegradpunkte''s developer surface includes support and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 10.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pflegegradpunkte Domain Security
  slug: pflegegradpunkte-de-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pflegegradpunkte-de
tags:
- Care
- German
- Health
- Calculator
- Advisory
website: https://pflegegradpunkte.de/
---
