---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Let's Encrypt Agentic Access
  operation_count: 12
  slug: lets-encrypt-agentic-access
  summary_line: 12 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://acme-v02.api.letsencrypt.org
  baseurl_source: declared
  description: ACME account creation and management
  name: Let's Encrypt Account API
  phrasing_intents:
  - id: newAccount
    intent: Create or look up an ACME account
    question: How do I create a Let's Encrypt account with a new key?
  - id: updateAccount
    intent: Deactivate or update an ACME account
    question: How do I deactivate my Let's Encrypt account?
  - id: keyChange
    intent: Rotate an ACME account key
    question: How do I rotate the key on my ACME account?
  phrasing_ops: 3
  slug: lets-encrypt-account-api
- baseURL: https://acme-v02.api.letsencrypt.org
  baseurl_source: declared
  description: Domain control authorizations
  name: Let's Encrypt Authorization API
  phrasing_intents:
  - id: getAuthorization
    intent: Check an authorization's status
    question: Has my domain authorization been approved yet?
  phrasing_ops: 1
  slug: lets-encrypt-authorization-api
- baseURL: https://acme-v02.api.letsencrypt.org
  baseurl_source: declared
  description: Issued certificate retrieval and revocation
  name: Let's Encrypt Certificate API
  phrasing_intents:
  - id: getCertificate
    intent: Download an issued certificate
    question: How do I download the public certificate for a domain I issued?
  - id: revokeCertificate
    intent: Revoke a certificate
    question: How do I revoke a certificate I issued?
  phrasing_ops: 2
  slug: lets-encrypt-certificate-api
- baseURL: https://acme-v02.api.letsencrypt.org
  baseurl_source: declared
  description: Validation challenges (HTTP-01, DNS-01, TLS-ALPN-01)
  name: Let's Encrypt Challenge API
  phrasing_intents:
  - id: respondChallenge
    intent: Respond to a Let's Encrypt challenge
    question: How do I prove I control a domain during a certificate request?
  phrasing_ops: 1
  slug: lets-encrypt-challenge-api
- baseURL: https://acme-v02.api.letsencrypt.org
  baseurl_source: declared
  conformant_ops: 1
  description: Discovery document listing ACME resources
  name: Let's Encrypt Directory API
  phrasing_intents:
  - id: getDirectory
    intent: Get the ACME directory
    question: Where are the ACME endpoints for certificate issuance and renewal?
  phrasing_ops: 1
  slug: lets-encrypt-directory-api
- baseURL: https://acme-v02.api.letsencrypt.org
  baseurl_source: declared
  description: Anti-replay nonces for JWS-signed requests
  name: Let's Encrypt Nonce API
  phrasing_intents:
  - id: newNonce
    intent: Get a fresh replay nonce
    question: How do I get a fresh replay-nonce value for signing ACME requests?
  phrasing_ops: 1
  slug: lets-encrypt-nonce-api
- baseURL: https://acme-v02.api.letsencrypt.org
  baseurl_source: declared
  description: Certificate issuance orders
  name: Let's Encrypt Order API
  phrasing_intents:
  - id: newOrder
    intent: Request a new certificate order
    question: How do I request a certificate order from Let's Encrypt?
  - id: getOrder
    intent: Check a certificate order's status
    question: Has my certificate order finished processing?
  - id: finalizeOrder
    intent: Finalize a certificate order with a CSR
    question: How do I finalize an order with a certificate signing request?
  phrasing_ops: 3
  slug: lets-encrypt-order-api
artifact_total: 22
collections:
- collection_type: open
  name: Let's Encrypt ACME Account API
  slug: open-lets-encrypt-account-api
- collection_type: open
  name: Let's Encrypt ACME API
  slug: open-lets-encrypt-acme
- collection_type: open
  name: Let's Encrypt ACME Account Authorization API
  slug: open-lets-encrypt-authorization-api
- collection_type: open
  name: Let's Encrypt ACME Account Certificate API
  slug: open-lets-encrypt-certificate-api
- collection_type: open
  name: Let's Encrypt ACME Account Challenge API
  slug: open-lets-encrypt-challenge-api
- collection_type: open
  name: Let's Encrypt ACME Account Directory API
  slug: open-lets-encrypt-directory-api
- collection_type: open
  name: Let's Encrypt ACME Account Nonce API
  slug: open-lets-encrypt-nonce-api
- collection_type: open
  name: Let's Encrypt ACME Account Order API
  slug: open-lets-encrypt-order-api
common:
- group: commercial
  href: https://artifacts.apis.io/lets-encrypt/plans/lets-encrypt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lets-encrypt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lets-encrypt/rate-limits/lets-encrypt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lets-encrypt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lets-encrypt/finops/lets-encrypt-finops.yml
  title: ''
  type: FinOps
  url: finops/lets-encrypt-finops.yml
- group: other
  href: https://artifacts.apis.io/lets-encrypt/capabilities/lets-encrypt-capability-edges.yml
  title: Let's Encrypt Business Capability Map
  type: CapabilityMap
  url: capabilities/lets-encrypt-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.letsencrypt.org/
- group: agent
  href: https://artifacts.apis.io/lets-encrypt/agentic-access/lets-encrypt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lets-encrypt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lets-encrypt/security/lets-encrypt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lets-encrypt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lets-encrypt/security/lets-encrypt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lets-encrypt-domain-security.yml
- group: docs
  title: Let's Encrypt Documentation
  type: Documentation
  url: https://letsencrypt.org/docs/
- group: build
  title: Let's Encrypt GitHub
  type: GitHubOrg
  url: https://github.com/letsencrypt
- group: docs
  title: ACME RFC 8555
  type: Specification
  url: https://datatracker.ietf.org/doc/html/rfc8555
- group: company
  title: ''
  type: Blog
  url: https://letsencrypt.org/feed.xml
created: '2026-03-16'
description: Let's Encrypt is a free, automated, and open certificate authority run by the Internet Security Research Group affiliated with the Linux Foundation. It provides TLS certificates to secure the web, having issued billions of certificates to enable HTTPS for websites worldwide via the ACME protocol.
finops:
- has_sources: false
  method: generated
  name: Let's Encrypt Finops
  primary_unit: request
  service_category: API
  slug: lets-encrypt-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lets-encrypt.png
layout: provider
modified: '2026-05-19'
name: Let's Encrypt
nav: Providers
network: true
overview: 'Let''s Encrypt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Authorization API, Certificate API, and 4 more. Tagged areas include Certificates, Linux Foundation, Security, TLS, and ACME.


  The Let''s Encrypt catalog on APIs.io includes 1 Spectral governance ruleset.


  Let''s Encrypt''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Let's Encrypt Plans Pricing
  plan_count: 3
  slug: lets-encrypt-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Let's Encrypt Rate Limits
  slug: lets-encrypt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Let's Encrypt API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: lets-encrypt-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.12
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 44.5
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lets-encrypt/lets-encrypt-2026-06-20T184427.png
security:
- kind: domain-security
  name: Let's Encrypt Domain Security
  slug: lets-encrypt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Let's Encrypt Vulnerability Disclosure
  slug: lets-encrypt-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lets-encrypt
tags:
- Certificates
- Linux Foundation
- Security
- TLS
- ACME
- PKI
website: https://www.letsencrypt.org/
---
