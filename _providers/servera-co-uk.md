---
access_model:
  confidence: low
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 5
  name: Servera Agentic Access
  operation_count: 153
  slug: servera-co-uk-agentic-access
  summary_line: 153 operations · 70 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Invoices, invoice PDFs and your account balance.
  name: Servera Billing API
  slug: servera-co-uk-billing-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: The Catalog API from Servera — 2 operation(s) for catalog.
  name: Servera Catalog API
  slug: servera-co-uk-catalog-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Account contacts.
  name: Servera Contacts API
  slug: servera-co-uk-contacts-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Your domains and their DNS records (read and edit).
  name: Servera Domains API
  slug: servera-co-uk-domains-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: History of system emails sent to your account.
  name: Servera Emails API
  slug: servera-co-uk-emails-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: 'cPanel hosting add-ons - dedicated mail IPv4 (your account''s email sent from its own IP with its own PTR/HELO; the website is not moved): status, DNS records to set, price. Order it via POST /orders w'
  name: Servera Hosting API
  slug: servera-co-uk-hosting-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Your account activity log.
  name: Servera Logs API
  slug: servera-co-uk-logs-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Email delivery & protection - delivery trace, RBL checks, whitelists, trusted senders, autoresponders.
  name: Servera Mail API
  slug: servera-co-uk-mail-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Malicious-code scanning for your cPanel hosting - start scans, read results, and schedule periodic scans with email notifications to you and extra contacts.
  name: Servera Malware API
  slug: servera-co-uk-malware-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: API status and the account your key belongs to.
  name: Servera Meta API
  slug: servera-co-uk-meta-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: VPC networks and their firewall.
  name: Servera Networks API
  slug: servera-co-uk-networks-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: List and inspect your orders.
  name: Servera Orders API
  slug: servera-co-uk-orders-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: 'Partner integration: create an end customer and place an order for partner-allowed products in one call. Requires the partner:provision scope.'
  name: Servera Partner Provisioning API
  slug: servera-co-uk-partner-provisioning-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Shared-hosting IP blocks - check and self-unblock.
  name: Servera Security API
  slug: servera-co-uk-security-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Issue and manage Let's Encrypt certificates for your domains. We auto-detect the best validation method (hosting AutoSSL, DNS-01, or edge) and can install, return, or proxy the certificate. Free. Alwa
  name: Servera SSL API
  slug: servera-co-uk-ssl-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: 'Organise your services and domains: assign tags (labels) from a predefined grouped catalog or your own custom text, and keep a free-text comment on each. The comment is visible to you and to Servera s'
  name: Servera Tags API
  slug: servera-co-uk-tags-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Read, open and reply to support tickets.
  name: Servera Tickets API
  slug: servera-co-uk-tickets-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Account users - list, invite, resend invitations.
  name: Servera Users API
  slug: servera-co-uk-users-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Security violations on your services (malware, mail abuse, abuse) - view the lifecycle and evidence, and reply while a case is active.
  name: Servera Violations API
  slug: servera-co-uk-violations-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Virtual Routers - WireGuard, public IPs, attached VMs.
  name: Servera Virtual Router API
  slug: servera-co-uk-virtual-router-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Control your virtual servers - status, metrics, power, snapshots, backups, firewall, OS reinstall.
  name: Servera VPS API
  slug: servera-co-uk-vps-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: Web Application Firewall - domains, presets, rules, lists, bot policy.
  name: Servera WAF API
  slug: servera-co-uk-waf-api
- baseURL: https://developers.servera.co.uk
  baseurl_source: declared
  description: The Webmail GEO API from Servera — 6 operation(s) for webmail geo.
  name: Servera Webmail GEO API
  slug: servera-co-uk-webmail-geo-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/servera-co-uk/capabilities/servera-co-uk-capability-edges.yml
  title: Servera Business Capability Map
  type: CapabilityMap
  url: capabilities/servera-co-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/servera-co-uk/agentic-access/servera-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/servera-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/servera-co-uk/rules/servera-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/servera-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/servera-co-uk/json-ld/servera-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/servera-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/servera-co-uk/vocabulary/servera-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/servera-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/servera-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/servera-co-uk/data-model/servera-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/servera-co-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/servera-co-uk/conventions/servera-co-uk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/servera-co-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/servera-co-uk/conventions/servera-co-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/servera-co-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/servera-co-uk/errors/servera-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/servera-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/servera-co-uk/conformance/servera-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/servera-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/servera-co-uk/llms/servera-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servera-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/servera-co-uk/mcp/servera-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/servera-co-uk-mcp.yml
- group: other
  href: https://artifacts.apis.io/servera-co-uk/hosts/servera-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servera-co-uk-hosts.yml
- group: auth
  href: https://artifacts.apis.io/servera-co-uk/authentication/servera-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/servera-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/servera-co-uk/security/servera-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servera-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://servera.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.servera.co.uk/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.servera.co.uk/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://developers.servera.co.uk/
- group: operate
  title: ''
  type: Support
  url: https://servera.co.uk/client/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://servera.co.uk/legal?doc=privacy-policy
created: '2026-11-24'
description: Servera is a UK‑based infrastructure partner offering dedicated servers, VPS, VDS, web hosting, VPN services and domain registration. With over 11 years of experience, thousands of active services and its own data centre, Servera provides high‑performance NVMe SSD storage, DDoS protection, BGP network management and a modern client area. The company emphasizes reliable connectivity, 24/7 support and AI‑driven management via Servera AI, positioning itself as a comprehensive solution for businesses and developers needing robust hosting and networking infrastructure.
image: https://servera.co.uk/uploads/og/site-1-og-f482fd68.png
json_schemas:
- name: ContactData
  property_count: 19
  slug: servera-co-uk-contact-data
- name: MalwareNotifyBody
  property_count: 8
  slug: servera-co-uk-malware-notify-body
- name: PartnerCustomerPatch
  property_count: 13
  slug: servera-co-uk-partner-customer-patch
- name: PartnerPayResult
  property_count: 17
  slug: servera-co-uk-partner-pay-result
- name: PartnerProvisionBody
  property_count: 6
  slug: servera-co-uk-partner-provision-body
- name: PartnerServiceInfo
  property_count: 11
  slug: servera-co-uk-partner-service-info
jsonld:
- class_count: 72
  name: Servera Co Uk Context
  property_count: 197
  slug: servera-co-uk-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.servera.lt requiring an API key.
  name: Servera MCP Server
  slug: servera-co-uk-mcp-yml
modified: '2026-11-24'
name: Servera
nav: Providers
network: true
overview: 'Servera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Billing API, Catalog API, Contacts API, and 20 more. Tagged areas include Hosting, Cloud, Infrastructure, VPS, and Dedicated Servers.


  The Servera catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Servera''s developer surface includes authentication, API reference, documentation, support, and 18 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Servera API Rules
  rule_count: 60
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 14
  slug: servera-co-uk-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 38.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Servera Authentication
  slug: servera-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Servera Domain Security
  slug: servera-co-uk-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: servera-co-uk-create-and-reply-ticket
  slug: servera-co-uk-create-and-reply-ticket
  url: https://artifacts.apis.io/servera-co-uk/skills/servera-co-uk-create-and-reply-ticket.md
- name: servera-co-uk-invite-and-list-users
  slug: servera-co-uk-invite-and-list-users
  url: https://artifacts.apis.io/servera-co-uk/skills/servera-co-uk-invite-and-list-users.md
- name: servera-co-uk-place-and-pay-order
  slug: servera-co-uk-place-and-pay-order
  url: https://artifacts.apis.io/servera-co-uk/skills/servera-co-uk-place-and-pay-order.md
- name: servera-co-uk-remove-dedicated-mail-ip
  slug: servera-co-uk-remove-dedicated-mail-ip
  url: https://artifacts.apis.io/servera-co-uk/skills/servera-co-uk-remove-dedicated-mail-ip.md
slug: servera-co-uk
tags:
- Hosting
- Cloud
- Infrastructure
- VPS
- Dedicated Servers
website: https://servera.co.uk/
---
