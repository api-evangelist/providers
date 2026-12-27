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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.fispan.com/
- group: design
  href: https://artifacts.apis.io/fispanservicesinc/conformance/fispanservicesinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fispanservicesinc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fispanservicesinc/llms/fispanservicesinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fispanservicesinc-llms.txt
- group: agent
  href: https://artifacts.apis.io/fispanservicesinc/mcp/fispanservicesinc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fispanservicesinc-mcp.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fispan.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.fispan.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fispan.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://fispan.com/resources/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://fispan.com/get-started/
- group: company
  title: ''
  type: Blog
  url: https://fispan.com/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fispan
- group: auth
  href: https://artifacts.apis.io/fispanservicesinc/security/fispanservicesinc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fispanservicesinc-trust-center.yml
- group: other
  href: https://artifacts.apis.io/fispanservicesinc/hosts/fispanservicesinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fispanservicesinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/fispanservicesinc/vendors/fispanservicesinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fispanservicesinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fispanservicesinc/security/fispanservicesinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fispanservicesinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fispan.com
coverage:
  checked: '2026-12-22'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL were found.
  evidence:
  - status: 200
    url: https://fispan.com/get-started/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Fispan provides embedded banking solutions that connect banks and businesses to ERP and accounting software. Its products include accounts payable, vendor payments, employee reimbursements, positive pay, remittance emails, accounts receivable automation, cash management, balances and transactions, book transfers, and bank feeds. The service is offered to banks, businesses, and consultants for streamlined financial operations within existing ERP platforms.
image: https://fispan.com/wp-content/uploads/2024/07/embedded-banking.png
layout: provider
mcp_servers:
- description: Remote MCP server at support.fispan.com.
  name: Fispanservicesinc MCP Server
  slug: fispanservicesinc-mcp-yml
modified: '2026-12-02'
name: Fispanservicesinc
nav: Providers
network: true
overview: 'Fispanservicesinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Embedded Banking, Accounts Payable, Cash Management, Bank Feeds, and ERP Integration.


  Fispanservicesinc''s developer surface includes support, getting-started guide, engineering blog, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 19.5
      score: 20.3
      weight: 0.15
    base: 17.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.8
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 53.3
    operational_transparency: 4.8
  previous_composite: 4.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fispanservicesinc Domain Security
  slug: fispanservicesinc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Fispanservicesinc Trust Center
  slug: fispanservicesinc-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: fispanservicesinc
tags:
- Embedded Banking
- Accounts Payable
- Cash Management
- Bank Feeds
- ERP Integration
- Fintech
- Payments
- Banking Solutions
website: https://fispan.com
---
