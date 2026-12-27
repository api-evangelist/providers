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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A remote, anonymous Model Context Protocol server, hosted by the GitBook docs platform and advertised in the VotingWorks llms.txt, that lets agents search and read the VotingWorks documentation (VxSui
  name: VotingWorks Docs MCP Server
  slug: docs-mcp-server
artifact_total: 6
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/votingworks/vxsuite/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/votingworks/security/votingworks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/votingworks-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/votingworks/conformance/votingworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/votingworks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/votingworks/llms/votingworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/votingworks-llms.txt
- group: agent
  href: https://artifacts.apis.io/votingworks/mcp/votingworks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/votingworks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/votingworks/well-known/votingworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/votingworks-well-known.yml
- group: other
  href: https://artifacts.apis.io/votingworks/hosts/votingworks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/votingworks-hosts.yml
- group: other
  href: https://artifacts.apis.io/votingworks/vendors/votingworks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/votingworks-vendors.yml
- group: auth
  href: https://artifacts.apis.io/votingworks/security/votingworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/votingworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voting.works
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voting.works
- group: company
  title: ''
  type: Blog
  url: https://www.voting.works/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/votingworks
- group: company
  title: ''
  type: Newsroom
  url: https://www.voting.works/press
- group: operate
  title: ''
  type: Support
  url: https://www.voting.works/contact
created: '2026-12-24'
description: 'VotingWorks is a nonpartisan 501(c)(3) nonprofit, founded in 2018, that builds open-source election technology: VxSuite, an EAC-certified paper-ballot voting system (hand-marked or ballot-marking-device ballots, precinct and central scanning, and VxAdmin tabulation), VxHub for election definition and ballot design, VxPollBook electronic pollbooks, and Arlo for risk-limiting post-election audits. It publishes no public HTTP API; its source code is on GitHub, its manuals and technical data packages are on a GitBook docs site that exposes a documentation-search MCP server, and VxSuite reads and writes NIST Common Data Format election files.'
image: https://www.voting.works/web/image/website/1/logo?unique=aee889e
layout: provider
mcp_servers:
- description: Documentation-search MCP server for VotingWorks Docs, hosted by the GitBook docs platform and advertised in the provider llms.txt. It searches and reads the VxSuite, VxHub, VxPollBook and Arlo manuals
  name: VotingWorks Docs MCP Server
  slug: docs-voting-works-home-gitbook-mcp
modified: '2026-12-24'
name: VotingWorks
nav: Providers
network: true
overview: 'VotingWorks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Elections, Voting Systems, Open Source, and Non-Profit.


  VotingWorks'' developer surface includes documentation, engineering blog, support, and 12 more developer resources.'
plans:
- name: VotingWorks Plans Pricing
  plan_count: 0
  slug: votingworks-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: VotingWorks Rate Limits
  slug: votingworks-rate-limits
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 13.3
      score: 18.0
      weight: 0.15
    base: 14.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.68
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 76.7
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VotingWorks Domain Security
  slug: votingworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VotingWorks Vulnerability Disclosure
  slug: votingworks-vulnerability-disclosure
  summary_line: contact published
slug: votingworks
tags:
- Company
- Elections
- Voting Systems
- Open Source
- Non-Profit
- Election Auditing
- Civic Technology
- GovTech
website: https://voting.works
---
