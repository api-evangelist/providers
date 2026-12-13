---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: The RESO Web API is the ratified transport standard for real estate data, defined as a profile of OData 4.0/4.01 (Web API Core 2.0.0 and 2.1.0). Servers MUST expose an OData XML metadata document at /
  name: RESO Web API
  slug: reso-web-api
- description: The RESO Cloud MCP Server is the one production API endpoint RESO itself operates. It speaks the Model Context Protocol over Streamable HTTP at https://services.reso.org/mcp and exposes the RESO toolc
  name: RESO Cloud MCP Server
  slug: reso-cloud-mcp
artifact_total: 15
asyncapis:
- description: ''
  name: Reso Webhooks
  slug: reso-webhooks
collections:
- collection_type: open
  name: API Collection
  slug: open-reso-dd-1
- collection_type: open
  name: API Collection
  slug: open-reso-dd-2
- collection_type: open
  name: API Collection
  slug: open-reso-dd-2
common:
- group: commercial
  href: https://artifacts.apis.io/reso/finops/reso-finops.yml
  title: ''
  type: FinOps
  url: finops/reso-finops.yml
- group: other
  href: https://artifacts.apis.io/reso/hosts/reso-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reso-hosts.yml
- group: build
  href: https://artifacts.apis.io/reso/integrations/reso-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/reso-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/reso/vendors/reso-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reso-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/reso/plans/reso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reso-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/RESOStandards/reso-tools/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/RESOStandards/reso-tools/releases
- group: auth
  href: https://artifacts.apis.io/reso/security/reso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reso-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reso.org/
- group: company
  title: ''
  type: About
  url: https://www.reso.org/about-reso/
- group: docs
  title: ''
  type: Documentation
  url: https://transport.reso.org/
- group: docs
  title: ''
  type: Specification
  url: https://www.reso.org/specs/
- group: docs
  title: ''
  type: Specification
  url: https://github.com/RESOStandards/transport/blob/main/proposals/reso-common-format.md
- group: docs
  title: ''
  type: Specification
  url: https://github.com/RESOStandards/transport/blob/main/proposals/validation-expressions.md
- group: other
  title: ''
  type: DataDictionary
  url: https://www.reso.org/data-dictionary/
- group: other
  title: ''
  type: DataDictionary
  url: https://dd.reso.org/
- group: other
  title: ''
  type: Identifiers
  url: https://www.reso.org/universal-parcel-identifier/
- group: build
  title: ''
  type: Tooling
  url: https://upi.reso.org/builder/
- group: auth
  title: ''
  type: Certification
  url: https://www.reso.org/certification/
- group: auth
  title: ''
  type: Certification
  url: https://certification.reso.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reso.org/certification-fee-schedule/
- group: other
  title: ''
  type: Membership
  url: https://www.reso.org/membership/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reso.org/eula/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RESOStandards
- group: company
  title: ''
  type: Blog
  url: https://www.reso.org/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.reso.org/feed/
- group: other
  title: ''
  type: Regulation
  url: https://www.nar.realtor/handbook-on-multiple-listing-policy/operational-issues-section-12-real-estate-transaction-standards-rets-policy-statement-790
- group: other
  title: ''
  type: Email
  url: mailto:dev@reso.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tools.reso.org/
- group: docs
  title: ''
  type: APIReference
  url: https://dd.reso.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.reso.org/developer-resources/
- group: operate
  title: ''
  type: Support
  url: https://www.reso.org/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.reso.org/developer-faqs/
- group: start
  title: ''
  type: SignUp
  url: https://www.reso.org/join/
- group: operate
  title: ''
  type: Roadmap
  url: https://transport.reso.org/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tools.reso.org/releases/
- group: operate
  href: https://artifacts.apis.io/reso/changelog/reso-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reso-changelog.yml
- group: design
  href: https://artifacts.apis.io/reso/lifecycle/reso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reso-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://transport.reso.org/versioning/
- group: design
  href: https://artifacts.apis.io/reso/conventions/reso-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reso-conventions.yml
- group: design
  href: https://artifacts.apis.io/reso/errors/reso-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reso-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/reso/authentication/reso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reso-authentication.yml
- group: design
  href: https://artifacts.apis.io/reso/conformance/reso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reso-conformance.yml
- group: build
  href: https://artifacts.apis.io/reso/packages/reso-packages.yml
  title: ''
  type: Packages
  url: packages/reso-packages.yml
- group: build
  href: https://artifacts.apis.io/reso/packages/reso-packages.yml
  title: ''
  type: SDKs
  url: packages/reso-packages.yml
- group: build
  href: https://artifacts.apis.io/reso/cli/reso-cli.yml
  title: ''
  type: CLI
  url: cli/reso-cli.yml
- group: start
  href: https://artifacts.apis.io/reso/sandbox/reso-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/reso-sandbox.yml
- group: design
  href: https://artifacts.apis.io/reso/components/reso-components.yml
  title: ''
  type: Components
  url: components/reso-components.yml
- group: design
  href: https://artifacts.apis.io/reso/data-model/reso-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reso-data-model.yml
- group: design
  href: https://artifacts.apis.io/reso/asyncapi/reso-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reso-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/reso/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/reso/skills/reso-query-a-certified-server.md
  title: ''
  type: AgentSkill
  url: skills/reso-query-a-certified-server.md
- group: agent
  href: https://artifacts.apis.io/reso/skills/reso-replicate-with-entityevent.md
  title: ''
  type: AgentSkill
  url: skills/reso-replicate-with-entityevent.md
- group: agent
  href: https://artifacts.apis.io/reso/skills/reso-certify-a-server.md
  title: ''
  type: AgentSkill
  url: skills/reso-certify-a-server.md
- group: agent
  href: https://artifacts.apis.io/reso/llms/reso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reso-llms.txt
- group: auth
  href: https://artifacts.apis.io/reso/security/reso-security-audit.yml
  title: ''
  type: SecurityAudit
  url: security/reso-security-audit.yml
- group: auth
  title: ''
  type: SecurityAudit
  url: https://tools.reso.org/security/
- group: commercial
  href: https://artifacts.apis.io/reso/terms/reso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reso-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/reso/deprecation/reso-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/reso-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/reso/eligibility/reso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reso-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/reso/data-license/reso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reso-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Provider documentation pages are rendered via JavaScript, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://www.reso.org/reso-web-api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-26'
description: 'RESO, the Real Estate Standards Organization, is the United States industry body that writes and certifies the machine-readable contract for residential real estate data. It publishes the RESO Data Dictionary (the field, enumeration and lookup vocabulary) and the RESO Web API (an OData 4.0/4.01 profile, Web API Core 2.0.0 ratified Jan 2021 and 2.1.0 ratified Dec 2023), plus the RESO Common Format, EntityEvent replication, Push Replication with Webhooks, Validation Expressions and the URN-based Universal Parcel Identifier (UPI). NAR Policy Statement 7.90 requires MLSs owned and operated by associations of REALTORS to implement the Data Dictionary and the Web API and to adopt new releases within one year of ratification, which makes this the only mandated machine-readable API contract in the API Evangelist sector study that is imposed by an industry body rather than a regulator. RESO itself operates no production API and holds no listing data: it certifies other people''s servers.
  Its specifications, reference OData EDMX metadata and Data Dictionary JSON are freely and anonymously downloadable from transport.reso.org and the RESOStandards GitHub organization (a EULA click-through wraps the reso.org copies), and the certification directory at reso.org/certificates and certification.reso.org is public without login. Reachability is the separate fact: a RESO-certified endpoint is run by a local MLS, and credentials for it are issued only after a data licence with that MLS is signed, so certification here means conformance, never public access.'
finops:
- has_sources: true
  method: derived
  name: RESO (Real Estate Standards Organization) Finops
  primary_unit: membership dues
  service_category: ''
  slug: reso-finops
  template: false
image: https://www.reso.org/wp-content/uploads/2021/04/RESO-Logo-Fullname_Horizontal_Blue.png
layout: provider
mcp_servers:
- description: Remote MCP server at services.reso.org; 10 tools listed.
  name: RESO MCP server manifest (hosted cloud server + local stdio server)
  slug: reso-mcp-server-manifest-hosted-cloud-server-local-stdio-server
modified: '2026-07-26'
name: RESO (Real Estate Standards Organization)
nav: Providers
network: true
overview: 'RESO (Real Estate Standards Organization) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, United States, RESO, MLS, and Property Listings.


  The RESO (Real Estate Standards Organization) catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  RESO (Real Estate Standards Organization)''s developer surface includes documentation, pricing, engineering blog, API reference, getting-started guide, support, signup flow, and 54 more developer resources.'
plans:
- name: RESO (Real Estate Standards Organization) Plans Pricing
  plan_count: 11
  slug: reso-plans-pricing
- name: RESO (Real Estate Standards Organization) Price Estimates
  plan_count: 0
  slug: reso-price-estimates
random_paper: 21
score:
  band: strong
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 54.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.27
  coverage:
    artifact_dirs: 36
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 44.2
    developer_ergonomics: 80.8
    discoverability: 66.7
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 53.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reso/reso-2026-08-17T081530.png
security:
- kind: authentication
  name: RESO (Real Estate Standards Organization) Authentication
  slug: reso-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: RESO (Real Estate Standards Organization) Domain Security
  slug: reso-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: certify-a-server-against-reso-standards
  slug: reso-certify-a-server
- name: query-a-reso-certified-web-api-server
  slug: reso-query-a-certified-server
- name: replicate-a-reso-feed-with-entityevent-and-webhooks
  slug: reso-replicate-with-entityevent
slug: reso
tags:
- Real Estate
- United States
- RESO
- MLS
- Property Listings
- Data Standards
- OData
- Industry Body
- IDX
- PropTech
website: https://www.reso.org/
---
