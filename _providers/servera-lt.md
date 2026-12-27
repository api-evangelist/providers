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
  band: agent-ready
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 5
  name: Servera Agentic Access
  operation_count: 153
  slug: servera-lt-agentic-access
  summary_line: 153 operations · 70 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Invoices, invoice PDFs and your account balance.
  name: Servera Billing API
  slug: servera-lt-billing-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: The Catalog API from Servera — 2 operation(s) for catalog.
  name: Servera Catalog API
  slug: servera-lt-catalog-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Account contacts.
  name: Servera Contacts API
  slug: servera-lt-contacts-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Your domains and their DNS records (read and edit).
  name: Servera Domains API
  slug: servera-lt-domains-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: History of system emails sent to your account.
  name: Servera Emails API
  slug: servera-lt-emails-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: 'cPanel hosting add-ons - dedicated mail IPv4 (your account''s email sent from its own IP with its own PTR/HELO; the website is not moved): status, DNS records to set, price. Order it via POST /orders w'
  name: Servera Hosting API
  slug: servera-lt-hosting-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Your account activity log.
  name: Servera Logs API
  slug: servera-lt-logs-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Email delivery & protection - delivery trace, RBL checks, whitelists, trusted senders, autoresponders.
  name: Servera Mail API
  slug: servera-lt-mail-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Malicious-code scanning for your cPanel hosting - start scans, read results, and schedule periodic scans with email notifications to you and extra contacts.
  name: Servera Malware API
  slug: servera-lt-malware-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: API status and the account your key belongs to.
  name: Servera Meta API
  slug: servera-lt-meta-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: VPC networks and their firewall.
  name: Servera Networks API
  slug: servera-lt-networks-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: List and inspect your orders.
  name: Servera Orders API
  slug: servera-lt-orders-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: 'Partner integration: create an end customer and place an order for partner-allowed products in one call. Requires the partner:provision scope.'
  name: Servera Partner Provisioning API
  slug: servera-lt-partner-provisioning-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Shared-hosting IP blocks - check and self-unblock.
  name: Servera Security API
  slug: servera-lt-security-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Issue and manage Let's Encrypt certificates for your domains. We auto-detect the best validation method (hosting AutoSSL, DNS-01, or edge) and can install, return, or proxy the certificate. Free. Alwa
  name: Servera SSL API
  slug: servera-lt-ssl-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: 'Organise your services and domains: assign tags (labels) from a predefined grouped catalog or your own custom text, and keep a free-text comment on each. The comment is visible to you and to Servera s'
  name: Servera Tags API
  slug: servera-lt-tags-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Read, open and reply to support tickets.
  name: Servera Tickets API
  slug: servera-lt-tickets-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Account users - list, invite, resend invitations.
  name: Servera Users API
  slug: servera-lt-users-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Security violations on your services (malware, mail abuse, abuse) - view the lifecycle and evidence, and reply while a case is active.
  name: Servera Violations API
  slug: servera-lt-violations-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Virtual Routers - WireGuard, public IPs, attached VMs.
  name: Servera Virtual Router API
  slug: servera-lt-virtual-router-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Control your virtual servers - status, metrics, power, snapshots, backups, firewall, OS reinstall.
  name: Servera VPS API
  slug: servera-lt-vps-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: Web Application Firewall - domains, presets, rules, lists, bot policy.
  name: Servera WAF API
  slug: servera-lt-waf-api
- baseURL: https://developers.servera.lt
  baseurl_source: declared
  description: The Webmail GEO API from Servera — 6 operation(s) for webmail geo.
  name: Servera Webmail GEO API
  slug: servera-lt-webmail-geo-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/servera-lt/capabilities/servera-lt-capability-edges.yml
  title: Servera Business Capability Map
  type: CapabilityMap
  url: capabilities/servera-lt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/servera-lt/agentic-access/servera-lt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/servera-lt-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/servera-lt/rules/servera-lt-rules.yml
  title: ''
  type: Spectral
  url: rules/servera-lt-rules.yml
- group: design
  href: https://artifacts.apis.io/servera-lt/json-ld/servera-lt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/servera-lt-context.jsonld
- group: design
  href: https://artifacts.apis.io/servera-lt/vocabulary/servera-lt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/servera-lt-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/servera-lt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/servera-lt/data-model/servera-lt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/servera-lt-data-model.yml
- group: design
  href: https://artifacts.apis.io/servera-lt/conventions/servera-lt-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/servera-lt-conventions.yml
- group: design
  href: https://artifacts.apis.io/servera-lt/conventions/servera-lt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/servera-lt-conventions.yml
- group: design
  href: https://artifacts.apis.io/servera-lt/errors/servera-lt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/servera-lt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/servera-lt/conformance/servera-lt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/servera-lt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/servera-lt/llms/servera-lt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servera-lt-llms.txt
- group: other
  href: https://artifacts.apis.io/servera-lt/hosts/servera-lt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servera-lt-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.servera.lt\n```\nEvery
- group: docs
  title: ''
  type: APIReference
  url: https://developers.servera.lt/
- group: auth
  href: https://artifacts.apis.io/servera-lt/authentication/servera-lt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/servera-lt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/servera-lt/security/servera-lt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servera-lt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://servera.lt/
created: '2026-11-24'
description: Servera provides Linux VPS, VDS, dedicated servers, managed cPanel hosting, Windows VM and VPN solutions. With NVMe SSD storage, European data centers, and 24/7 support, they target businesses needing reliable, high-performance hosting and networking services across multiple languages and currencies.
image: https://servera.lt/uploads/og/site-13-og-8aacc0d7.png
json_schemas:
- name: ContactData
  property_count: 19
  slug: servera-lt-contact-data
- name: MalwareNotifyBody
  property_count: 8
  slug: servera-lt-malware-notify-body
- name: PartnerCustomerPatch
  property_count: 13
  slug: servera-lt-partner-customer-patch
- name: PartnerPayResult
  property_count: 17
  slug: servera-lt-partner-pay-result
- name: PartnerProvisionBody
  property_count: 6
  slug: servera-lt-partner-provision-body
- name: PartnerServiceInfo
  property_count: 11
  slug: servera-lt-partner-service-info
jsonld:
- class_count: 72
  name: Servera Lt Context
  property_count: 197
  slug: servera-lt-context
layout: provider
modified: '2026-11-24'
name: Servera
nav: Providers
network: true
overview: 'Servera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Billing API, Catalog API, Contacts API, and 20 more. Tagged areas include Company, Hosting, VPS, Dedicated Servers, and VPN.


  The Servera catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Servera''s developer surface includes API reference, authentication, and 16 more developer resources.'
random_paper: 29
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
  slug: servera-lt-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 33.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.58
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Servera Authentication
  slug: servera-lt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Servera Domain Security
  slug: servera-lt-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: servera-lt-create-and-list-snapshots
  slug: servera-lt-create-and-list-snapshots
  url: https://artifacts.apis.io/servera-lt/skills/servera-lt-create-and-list-snapshots.md
- name: servera-lt-create-contact
  slug: servera-lt-create-contact
  url: https://artifacts.apis.io/servera-lt/skills/servera-lt-create-contact.md
- name: servera-lt-invite-and-list-users
  slug: servera-lt-invite-and-list-users
  url: https://artifacts.apis.io/servera-lt/skills/servera-lt-invite-and-list-users.md
- name: servera-lt-order-processing
  slug: servera-lt-order-processing
  url: https://artifacts.apis.io/servera-lt/skills/servera-lt-order-processing.md
- name: servera-lt-remove-dedicated-mail-ip
  slug: servera-lt-remove-dedicated-mail-ip
  url: https://artifacts.apis.io/servera-lt/skills/servera-lt-remove-dedicated-mail-ip.md
slug: servera-lt
tags:
- Company
- Hosting
- VPS
- Dedicated Servers
- VPN
website: https://servera.lt/
---
