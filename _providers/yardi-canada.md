---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Yardi Canada Agentic Access
  operation_count: 8
  slug: yardi-canada-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: 'The documented family of Voyager web-service interfaces that Yardi Canada clients and their vendors integrate against — Collections, Commercial, Construction, Internet Listing Service (ILS) and Guest '
  name: Yardi Voyager Standard Interfaces
  slug: yardi-voyager-standard-interfaces
- description: The RentCafe marketing, leasing and resident-services API, used by Yardi Canada's multifamily clients and their vendors. Yardi's published RentCafe API Terms of Use names concrete operations in its Sc
  name: RentCafe API
  slug: rentcafe-api
- description: Yardi's first-party Model Context Protocol server, announced in early access on 2025-09-10 and described as available now in Virtuoso Enterprise on 2026-06-16. Listed on the Anthropic connector direct
  name: Yardi Virtuoso Connector (MCP)
  slug: yardi-virtuoso-connector-mcp
- baseURL: https://mcp.virtuoso.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Per-product and per-region service components
  name: Yardi Canada Components API
  slug: yardi-canada-components-api
- baseURL: https://mcp.virtuoso.ai
  baseurl_source: declared
  conformant_ops: 2
  description: Unplanned service incidents and their updates
  name: Yardi Canada Incidents API
  slug: yardi-canada-incidents-api
- baseURL: https://mcp.virtuoso.ai
  baseurl_source: declared
  conformant_ops: 3
  description: Scheduled maintenance windows
  name: Yardi Canada Maintenance API
  slug: yardi-canada-maintenance-api
- baseURL: https://mcp.virtuoso.ai
  baseurl_source: declared
  conformant_ops: 2
  description: Rolled-up page status
  name: Yardi Canada Status API
  slug: yardi-canada-status-api
artifact_total: 18
collections:
- collection_type: open
  name: Yardi Systems Status API
  slug: open-yardi-canada-status
common:
- group: other
  href: https://artifacts.apis.io/yardi-canada/capabilities/yardi-canada-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/yardi-canada-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yardi-canada/agentic-access/yardi-canada-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yardi-canada-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yardi-canada/security/yardi-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yardi-canada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.yardibreeze.ca/
- group: company
  title: ''
  type: Website
  url: https://www.yardi.com/
- group: company
  title: ''
  type: About
  url: https://www.yardi.com/blog/global/yardi-canada-ltd-celebrates-25-years/37395.html
- group: company
  title: ''
  type: Partners
  url: https://www.yardi.com/company/become-an-interface-partner/
- group: docs
  title: ''
  type: Documentation
  url: https://www.yardi.com/services/interfaces/standard-interface-options/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resources.yardi.com/legal/rc-api-tou/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/YardiSystems
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yardi
- group: agent
  href: https://artifacts.apis.io/yardi-canada/mcp/yardi-canada-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yardi-canada-mcp.yml
- group: build
  href: https://artifacts.apis.io/yardi-canada/mcp/yardi-canada-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/yardi-canada-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/yardi-canada/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/yardi-canada/authentication/yardi-canada-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yardi-canada-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yardi-canada/scopes/yardi-canada-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/yardi-canada-scopes.yml
- group: agent
  href: https://artifacts.apis.io/yardi-canada/well-known/yardi-canada-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yardi-canada-well-known.yml
- group: design
  href: https://artifacts.apis.io/yardi-canada/conformance/yardi-canada-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yardi-canada-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.yardi.com/company/cloud-security/
- group: auth
  href: https://artifacts.apis.io/yardi-canada/security/yardi-canada-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yardi-canada-trust-center.yml
- group: design
  href: https://artifacts.apis.io/yardi-canada/lifecycle/yardi-canada-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yardi-canada-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.yardi.com/
- group: operate
  href: https://artifacts.apis.io/yardi-canada/changelog/yardi-canada-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yardi-canada-changelog.yml
- group: design
  href: https://artifacts.apis.io/yardi-canada/conventions/yardi-canada-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yardi-canada-conventions.yml
- group: design
  href: https://artifacts.apis.io/yardi-canada/data-model/yardi-canada-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yardi-canada-data-model.yml
- group: build
  href: https://artifacts.apis.io/yardi-canada/packages/yardi-canada-packages.yml
  title: ''
  type: Packages
  url: packages/yardi-canada-packages.yml
- group: agent
  href: https://artifacts.apis.io/yardi-canada/llms/yardi-canada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yardi-canada-llms.txt
- group: other
  href: https://artifacts.apis.io/yardi-canada/overlays/yardi-canada-status-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/yardi-canada-status-overlay.yaml
- group: operate
  title: ''
  type: Support
  url: https://www.yardi.com/company/technical-support/
- group: start
  title: ''
  type: Login
  url: https://clientcentral.yardi.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resources.yardi.com/legal/privacy-statement/
- group: commercial
  title: ''
  type: Legal
  url: https://www.yardi.com/company/legal/
- group: company
  title: ''
  type: Blog
  url: https://www.yardibreeze.ca/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.yardibreeze.ca/feed/
- group: company
  title: ''
  type: News
  url: https://www.yardi.com/news/
- group: company
  title: ''
  type: Careers
  url: https://www.yardi.com/careers/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.yardi.com/company/contact-us/
- group: commercial
  href: https://artifacts.apis.io/yardi-canada/terms/yardi-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yardi-canada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yardi-canada/privacy/yardi-canada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yardi-canada-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yardi-canada/eligibility/yardi-canada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yardi-canada-eligibility.yml
created: '2026-07-26'
description: 'Yardi Canada Ltd. is the Canadian subsidiary of Yardi Systems, Inc. (Goleta, California), opened in Mississauga in 1998 and now headquartered in Toronto with regional offices in Saskatoon and Vancouver and roughly 500 staff. It sells, implements and supports the Yardi property and investment management stack in Canada — Voyager, Breeze Premier, RentCafe, Home IQ, Matrix and Pulse — across residential, commercial, affordable, senior living and investment portfolios, and its Canadian footprint grew by acquisition: Point2 Technologies in Saskatoon in 2010, an EnerNOC division in Vancouver in 2016, and Planimetron in Toronto in 2022. It sits on the systems-of-record rung of the value chain rather than the listing or land-registration rung — it is the ledger and operating platform a landlord or asset manager runs on, not a portal like REALTOR.ca and not a registry operator like Teranet. Its API posture, stated honestly, is licensed-access-only and partner-gated. There is no public
  developer portal: developer., developers., api. and docs. hosts do not resolve on either yardi.ca or yardi.com, and the primary Canadian domain yardi.ca — registered to Yardi Systems, Inc. since 2003 — resolves to 104.156.161.80 but serves no web content at all (TCP 443 and 80 both time out). Real interfaces exist, but only behind the Interface Partnership Program: an application, a signed Data Exchange Agreement per interface type, a company at least two years old with three or more active Voyager clients, and an annual per-interface fee. RESO is absent entirely — Yardi appears nowhere in the RESO certification directory — which is the expected result for a Canadian property management vendor, because Canadian residential listings move through CREA''s DDF and REALTOR.ca rather than through RESO-certified MLS endpoints. Two public, machine-readable surfaces do exist and neither of them is REST. Yardi ships a first-party MCP server — the Yardi Virtuoso Connector, listed on the Anthropic
  connector directory and served from mcp.virtuoso.ai — whose OAuth 2.1 authorization contract (RFC 8414 and RFC 9728 metadata, PKCE, dynamic client registration) is published anonymously even though its tool list is not. And status.yardi.com runs a full Atlassian Statuspage with a public JSON API across 134 components in 16 product groups, seven of which carry an explicit Canada component — the only anonymous, machine-readable signal of Yardi Canada''s production service health.'
image: https://www.yardi.com/wp-content/themes/cmw-standard-v2-theme/images/icons/apple-touch-icon-152x152.png
layout: provider
mcp_servers:
- description: 'Yardi ships a real, first-party, hosted MCP server — the Yardi Virtuoso Connector — and it is the single most important correction to the earlier reading of this provider. Yardi publishes no OpenAPI, '
  name: Yardi Virtuoso
  slug: yardi-virtuoso
modified: '2026-07-26'
name: Yardi Canada
nav: Providers
network: true
overview: 'Yardi Canada publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Components API, Incidents API, Maintenance API, and 4 more. Tagged areas include Real Estate, Canada, Property Management, Rentals, and Commercial Real Estate.


  The Yardi Canada catalog on APIs.io includes 1 Spectral governance ruleset.


  Yardi Canada''s developer surface includes documentation, authentication, changelog, support, legal docs, engineering blog, product news, and 33 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Yardi Canada API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: yardi-canada-rules
scopes:
- name: Yardi Canada Scopes
  scope_count: 4
  slug: yardi-canada-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.32
      facet: regulatory
      mean: 19.5
      score: 35.0
      weight: 0.15
    base: 52.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.37
  coverage:
    artifact_dirs: 32
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 82.6
    contract_governance: 31.8
    contract_quality: 51.8
    developer_ergonomics: 41.3
    discoverability: 61.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/yardi-canada/yardi-canada-2026-08-17T083014.png
security:
- kind: authentication
  name: Yardi Canada Authentication
  slug: yardi-canada-authentication
  summary_line: oauth2/opaque-token/none · 4 schemes
- kind: domain-security
  name: Yardi Canada Domain Security
  slug: yardi-canada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Yardi Canada Trust Center
  slug: yardi-canada-trust-center
  summary_line: SOC 2 (annual), SOC 1 (biannual), SSAE 18, PCI, HIPAA, Sarbanes-Oxley, CSA STAR Level 2, FIPS 140-2 (key management)
skill_count: 3
skills:
- name: Check Yardi Canada service health
  slug: yardi-canada-check-canada-service-health
- name: Connect to the Yardi Virtuoso MCP server
  slug: yardi-canada-connect-virtuoso-mcp
- name: Watch Yardi Canada maintenance windows
  slug: yardi-canada-watch-canada-maintenance
slug: yardi-canada
tags:
- Real Estate
- Canada
- Property Management
- Rentals
- Commercial Real Estate
- PropTech
- Multifamily
- Affordable Housing
- Senior Living
- Investment Management
- Tenancy
- Payments
- MCP
- Artificial Intelligence
website: https://www.yardibreeze.ca/
---
