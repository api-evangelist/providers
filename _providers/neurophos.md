---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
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
    agent_card: false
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
    mcp_server: verified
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
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live, unauthenticated Model Context Protocol endpoint served from the neurophos.com host and advertised in the company's own llms.txt. It is provided by the Wix site platform rather than authored by
  name: Neurophos Site MCP
  slug: neurophos-site-mcp
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.neurophos.com/news
- group: company
  title: ''
  type: Website
  url: https://www.neurophos.com/
- group: agent
  href: https://artifacts.apis.io/neurophos/mcp/neurophos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neurophos-mcp.yml
- group: agent
  href: https://artifacts.apis.io/neurophos/llms/neurophos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neurophos-llms.txt
- group: agent
  href: https://artifacts.apis.io/neurophos/well-known/neurophos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neurophos-well-known.yml
- group: auth
  href: https://artifacts.apis.io/neurophos/authentication/neurophos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neurophos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/neurophos/security/neurophos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurophos-domain-security.yml
- group: design
  href: https://artifacts.apis.io/neurophos/conformance/neurophos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neurophos-conformance.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Neurophos
- group: company
  title: ''
  type: News
  url: https://www.neurophos.com/resources/news
- group: company
  title: ''
  type: Careers
  url: https://www.neurophos.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.neurophos.com/contact
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/neurophos_stock/
created: '2026-08-04'
description: 'Neurophos is an Austin, Texas semiconductor company, spun out of Duke University in 2020, building photonic AI inference silicon. Its Optical Processing Unit (OPU) integrates over a million micron-scale dynamic optical metasurface modulators — technology descended from metamaterials research — onto a single chip, performing the matrix multiplications behind AI inference in light rather than electrons. The company markets the T100 OPU as a drop-in data-center alternative to GPUs, publishing chip and server configurations rated at 235 TOPS/W with HBM-backed memory, and lists Triton and JAX as supported software frameworks. Neurophos raised a $110M Series A in January 2026 led by Gates Frontier with M12, Carbon Direct, Aramco Ventures and Bosch Ventures. It sells hardware, not software services: there is no developer program, no public API and no SDK. The only machine-readable surfaces at its domain are an llms.txt and the Wix-platform site MCP endpoint that llms.txt advertises.'
image: https://static.wixstatic.com/media/79aa3c_0cf41cb45de44d92ab97f571e6d733ff~mv2.jpg/v1/fill/w_1942,h_931,al_c/79aa3c_0cf41cb45de44d92ab97f571e6d733ff~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.neurophos.com over HTTP; 9 tools listed.
  name: Neurophos MCP Server
  slug: neurophos-site-mcp
modified: '2026-10-06'
name: Neurophos
nav: Providers
network: true
overview: 'Neurophos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photonics, Optical Computing, Inference, and AI Accelerators.


  Neurophos'' developer surface includes engineering blog, authentication, product news, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 11.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 76.7
    operational_transparency: 4.8
  previous_composite: 11.3
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neurophos/neurophos-2026-08-07T185039.png
security:
- kind: authentication
  name: Neurophos Authentication
  slug: neurophos-authentication
  summary_line: none/bearer-token · 2 schemes
- kind: domain-security
  name: Neurophos Domain Security
  slug: neurophos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: neurophos
tags:
- Company
- Photonics
- Optical Computing
- Inference
- AI Accelerators
- Semiconductors
- Metamaterials
- Data Center
- Deep Tech
- MCP
website: https://www.neurophos.com/
---
