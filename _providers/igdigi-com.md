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
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API not available; the company provides custom software services without a public developer portal.
  name: IG Digital Lab API
  slug: ig-digital-lab-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/igdigi-com/llms/igdigi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/igdigi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/igdigi-com/mcp/igdigi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/igdigi-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/igdigi-com/well-known/igdigi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/igdigi-com-security.txt
- group: auth
  href: https://artifacts.apis.io/igdigi-com/well-known/igdigi-com-firstreply-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/igdigi-com-firstreply-security.txt
- group: agent
  href: https://artifacts.apis.io/igdigi-com/well-known/igdigi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/igdigi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/igdigi-com/hosts/igdigi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/igdigi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/igdigi-com/vendors/igdigi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/igdigi-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://igdigi.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://igdigi.com/terms
- group: auth
  title: ''
  type: Security
  url: https://igdigi.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://igdigi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://igdigi.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/igdigitallab
- group: auth
  href: https://artifacts.apis.io/igdigi-com/security/igdigi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/igdigi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/igdigi-com/security/igdigi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igdigi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://igdigi.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/igdigitallab/instagram-to-website
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/igdigitallab/claude-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://igdigi.com/.well-known/agent-skills/index.json
coverage:
  detail: No public API documentation or machine‑readable contract was found on the provider's sites.
  evidence:
  - status: 200
    url: https://portal.igdigi.com/
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: IG Digital Lab, based in Sacramento, CA, provides custom software development, web applications, AI-driven call and chat solutions, workflow automation, and server and device management services. The company emphasizes free audits and integrates modern technologies to help businesses streamline operations and enhance digital presence.
image: https://igdigi.com/assets/images/og-cover.jpg?v=20260927
layout: provider
mcp_servers:
- description: Remote MCP server at igdigi.com.
  name: IG Digital Lab MCP Server
  slug: igdigi-com-mcp-yml
modified: '2026-11-12'
name: IG Digital Lab
nav: Providers
network: true
overview: 'IG Digital Lab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software Development, AI Automation, Web Development, Mobile Development, and Call Center AI.


  IG Digital Lab''s developer surface includes pricing and 18 more developer resources.'
plans:
- name: IG Digital Lab Plans Pricing
  plan_count: 0
  slug: igdigi-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 76.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/igdigi-com/igdigi-com-2026-12-08T215922.png
security:
- kind: domain-security
  name: IG Digital Lab Domain Security
  slug: igdigi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: IG Digital Lab Vulnerability Disclosure
  slug: igdigi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: igdigi-com
tags:
- Software Development
- AI Automation
- Web Development
- Mobile Development
- Call Center AI
- Workflow Automation
- IT Support
- Small Business Services
website: https://igdigi.com/
---
