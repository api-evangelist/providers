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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 6
  name: Porkbun Agentic Access
  operation_count: 196
  slug: porkbun-com-agentic-access
  summary_line: 196 operations · 110 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Account credit balance, API spend controls, and onboarding
  name: Porkbun Account API
  slug: porkbun-com-account-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: 'Registered domains that are for sale: partner aftermarkets (Afternic, Sedo, Atom, NameBright, DAX), Porkbun Marketplace and DAX auctions, in one search. Read-only; buying happens on porkbun.com throug'
  name: Porkbun Aftermarket API
  slug: porkbun-com-aftermarket-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: '**Experimental.** ANS is an emerging standard (a Linux Foundation project; normative specs ANS-0..ANS-6 at https://github.com/agentnameservice/ans-spec, still drafts), and Porkbun''s registry, transpar'
  name: Porkbun Agent Naming (ANS) API
  slug: porkbun-com-agent-naming-ans-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Request API keys programmatically (`/apikey/request` + `/apikey/retrieve`, approved by the account holder in the browser), and revoke the key making a call (`/apikey/revoke`). **Site sharing:** let so
  name: Porkbun API Key Management API
  slug: porkbun-com-api-key-management-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Expired domains that did not sell at auction, offered at a fixed price with no bidding — first buyer at the current price takes the name. The price descends on a schedule, so a listing is often gone w
  name: Porkbun Closeouts API
  slug: porkbun-com-closeouts-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: 'Move a customer''s domains into **their own Cloudflare account**: we create the zone, copy across the DNS records we hold, and repoint the registry nameservers at Cloudflare. Two stages, and the first '
  name: Porkbun Cloudflare API
  slug: porkbun-com-cloudflare-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: The DNS API from Porkbun — 6 operation(s) for dns.
  name: Porkbun DNS API
  slug: porkbun-com-dns-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Domain availability (single or up to 25 at once), registration, nameservers, URL forwarding, glue records, and auto-renewal
  name: Porkbun Domain API
  slug: porkbun-com-domain-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: 'Email forwarding (forward an address at the domain to another mailbox) and email hosting (mailboxes: buy, set up, passwords)'
  name: Porkbun Email API
  slug: porkbun-com-email-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: 'Three products share these endpoints; the `sku` you pass to `/hosting/create` picks one: • **Secure Static Hosting**: you upload the files; Porkbun serves them over HTTPS. SKUs `PIXIESECURESTATIC…` • '
  name: Porkbun Hosting API
  slug: porkbun-com-hosting-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: 'A Link in Bio page: a single page of links, served on the domain (or, for the free plan that comes with .com registrations, forwarded to `<domain>.l.ink`). Edits made here show up immediately in the p'
  name: Porkbun Link in Bio API
  slug: porkbun-com-link-in-bio-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Browse domains listed for sale on Porkbun Marketplace (names Porkbun customers list themselves). To search every aftermarket at once (Afternic, Sedo, Atom, NameBright, DAX and Porkbun Marketplace), us
  name: Porkbun Marketplace API
  slug: porkbun-com-marketplace-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Credential-free mock server returning schema-accurate example responses for any endpoint.
  name: Porkbun Mock API
  slug: porkbun-com-mock-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Create, read, update and delete DNS records in **Porkbun's** nameservers, including DNSSEC. These endpoints manage the zone Porkbun serves. If a domain has been moved to a customer's own Cloudflare ac
  name: Porkbun Porkbun DNS API
  slug: porkbun-com-porkbun-dns-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Domain pricing across all supported TLDs — no authentication required
  name: Porkbun Pricing API
  slug: porkbun-com-pricing-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Isolated sandbox/test environment (sandbox API keys, pk1_sb_…).
  name: Porkbun Sandbox API
  slug: porkbun-com-sandbox-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Retrieve free SSL certificate bundles for domains registered at Porkbun
  name: Porkbun SSL API
  slug: porkbun-com-ssl-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: IP detection and credential verification
  name: Porkbun Utility API
  slug: porkbun-com-utility-api
- baseURL: https://api.porkbun.com/api/json/v3
  baseurl_source: declared
  description: Subscribe HTTPS endpoints to account events and Porkbun will `POST` a signed JSON payload to them as those events happen — no polling required. Manage endpoints with the **Webhooks** endpoints in this
  name: Porkbun Webhooks API
  slug: porkbun-com-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Porkbun Com Webhooks
  slug: porkbun-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/porkbun-com/capabilities/porkbun-com-capability-edges.yml
  title: Porkbun Business Capability Map
  type: CapabilityMap
  url: capabilities/porkbun-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/porkbun-com/agentic-access/porkbun-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/porkbun-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/porkbun-com/rules/porkbun-com-rules.yml
  title: ''
  type: Spectral
  url: rules/porkbun-com-rules.yml
- group: design
  href: https://artifacts.apis.io/porkbun-com/json-ld/porkbun-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/porkbun-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/porkbun-com/vocabulary/porkbun-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/porkbun-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/porkbun-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/porkbun-com/asyncapi/porkbun-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/porkbun-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/porkbun-com/data-model/porkbun-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/porkbun-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/porkbun-com/conventions/porkbun-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/porkbun-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/porkbun-com/conventions/porkbun-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/porkbun-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/porkbun-com/authentication/porkbun-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/porkbun-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/porkbun-com/errors/porkbun-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/porkbun-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/porkbun-com/conformance/porkbun-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/porkbun-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/porkbun-com/llms/porkbun-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/porkbun-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/porkbun-com/mcp/porkbun-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/porkbun-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/porkbun-com/well-known/porkbun-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/porkbun-com-security.txt
- group: agent
  href: https://artifacts.apis.io/porkbun-com/well-known/porkbun-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/porkbun-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/porkbun-com/hosts/porkbun-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/porkbun-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://porkbun.com/llms/webhooks
- group: operate
  title: ''
  type: Support
  url: https://porkbun.com/tld/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.porkbun.com/
- group: auth
  title: ''
  type: Security
  url: https://porkbun.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://porkbun.com/llms/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://porkbun.com/legal/agreement/privacy_policy
- group: commercial
  title: ''
  type: Pricing
  url: https://porkbun.com/llms/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://porkbun.com/tld/news
- group: other
  title: ''
  type: Leadership
  url: https://porkbun.com/tld/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/porkbundomains/
- group: docs
  title: ''
  type: Documentation
  url: https://porkbun.com/llms/guides
- group: company
  title: ''
  type: Blog
  url: https://blog.porkbun.com
- group: start
  title: ''
  type: GettingStarted
  url: https://porkbun.com/llms/agent-setup
- group: auth
  href: https://artifacts.apis.io/porkbun-com/security/porkbun-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/porkbun-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/porkbun-com/security/porkbun-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/porkbun-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://porkbun.com/
created: '2026-11-21'
description: Porkbun is a domain registrar and web services provider based in the United States. It offers domain registration, transfers, web hosting, email services, SSL certificates, and a range of related tools. With over 4 million domains managed for more than 750,000 customers, Porkbun emphasizes low prices, a clean user experience, and a commitment to privacy and security. The company also provides an API for domain management and various developer resources.
image: https://porkbun.com/images/porkbun-logo-1200x1200.png
json_schemas:
- name: AnsVerifyHostResponse
  property_count: 17
  slug: porkbun-com-ans-verify-host-response
- name: CheckDomainResponse
  property_count: 4
  slug: porkbun-com-check-domain-response
- name: CreateDomainRequest
  property_count: 10
  slug: porkbun-com-create-domain-request
- name: DryRunPreviewResponse
  property_count: 18
  slug: porkbun-com-dry-run-preview-response
- name: ListAllRequest
  property_count: 18
  slug: porkbun-com-list-all-request
- name: TransferDomainRequest
  property_count: 9
  slug: porkbun-com-transfer-domain-request
jsonld:
- class_count: 71
  name: Porkbun Com Context
  property_count: 245
  slug: porkbun-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.porkbun.com requiring OAuth.
  name: Porkbun MCP Server
  slug: porkbun-com-mcp-yml
modified: '2026-11-21'
name: Porkbun
nav: Providers
network: true
overview: 'Porkbun publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Aftermarket API, Agent Naming (ANS) API, and 16 more. Tagged areas include Company, Domain Registrar, Web Hosting, DNS, and SSL.


  The Porkbun catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Porkbun''s developer surface includes authentication, support, sandbox, pricing, documentation, engineering blog, getting-started guide, and 27 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Porkbun API Rules
  rule_count: 66
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 10
  slug: porkbun-com-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 18.4
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.53
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 48.3
    discoverability: 88.3
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Porkbun Authentication
  slug: porkbun-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Porkbun Domain Security
  slug: porkbun-com-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Porkbun Vulnerability Disclosure
  slug: porkbun-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: porkbun-com-closeout-purchase
  slug: porkbun-com-closeout-purchase
  url: https://artifacts.apis.io/porkbun-com/skills/porkbun-com-closeout-purchase.md
- name: porkbun-com-configure-auto-topup
  slug: porkbun-com-configure-auto-topup
  url: https://artifacts.apis.io/porkbun-com/skills/porkbun-com-configure-auto-topup.md
- name: porkbun-com-create-and-test-webhook
  slug: porkbun-com-create-and-test-webhook
  url: https://artifacts.apis.io/porkbun-com/skills/porkbun-com-create-and-test-webhook.md
- name: porkbun-com-list-marketplace-listings
  slug: porkbun-com-list-marketplace-listings
  url: https://artifacts.apis.io/porkbun-com/skills/porkbun-com-list-marketplace-listings.md
slug: porkbun-com
tags:
- Company
- Domain Registrar
- Web Hosting
- DNS
- SSL
website: https://porkbun.com/
---
