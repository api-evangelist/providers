---
access_model:
  confidence: high
  label: Free · Institutional affiliation required
  onboarding: unknown
  pricing: free
  public: false
  source:
  - probed
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: HKBU's own SAML 2.0 identity provider, entityID https://buidp01.hkbu.edu.hk/idp/shibboleth, registered in eduGAIN by the Hong Kong Access Federation (HKAF) since 2018-03-14 with scope hkbu.edu.hk. The
  name: HKBU Identity Federation (Shibboleth IdP / SAML 2.0 metadata)
  slug: identity-federation
- description: HKBU runs its own generative-AI gateway at genai.hkbu.edu.hk, fronting third-party models (Anthropic, Google, Meta AI, OpenAI) for staff and students. Probing on 2026-08-30 found a live REST surface a
  name: HKBU GenAI Platform API (undocumented, key-gated)
  slug: genai-platform-api
- description: 'HKBU self-hosts Moodle at buelearning.hkbu.edu.hk on its own registrable domain. It publishes a live IMS LTI 1.3 Advantage tool-platform key set at /mod/lti/certs.php (HTTP 200, one RSA RS256 signing '
  name: HKBU Moodle — IMS LTI 1.3 platform + web services
  slug: moodle-lti-platform
- description: Backend host serving the official HKBU Mobile application (mapp-api.hkbu.edu.hk). The host resolves over TLS 1.3 with HSTS and serves app support content such as the app privacy notice (HTTP 200), but
  name: HKBU Mobile App Backend (gated)
  slug: mobile-app-backend
- description: 'HKBU Scholars is HKBU''s research information portal and institutional repository, and it is an Elsevier Pure tenancy: scholars.hkbu.edu.hk is a CNAME to hkbu.elsevierpure.com, and repository.hkbu.edu.'
  name: HKBU Scholars — Elsevier Pure tenancy (tenant relationship, contract not HKBU's)
  slug: scholars-pure-tenancy
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.hkbu.edu.hk/
- group: company
  title: ''
  type: Blog
  url: https://www.hkbu.edu.hk/en/whats-new.html
- group: other
  title: ''
  type: IdentityFederation
  url: https://buidp01.hkbu.edu.hk/idp/shibboleth
- group: build
  title: ''
  type: AITooling
  url: https://genai.hkbu.edu.hk/
- group: other
  title: ''
  type: AIPolicy
  url: https://ar.hkbu.edu.hk/student-services/learning-and-teaching/learning-and-teaching-strategy-and-policies/principles-for-the-use-of-generative-ai-tools-in-teaching-and-learning-and-assessment
- group: other
  title: ''
  type: ResearchRepository
  url: https://scholars.hkbu.edu.hk/
- group: other
  title: ''
  type: OpenData
  url: https://data-hub.hkbu.edu.hk/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hkbu.edu.hk/en/disclaimer.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bupdpo.hkbu.edu.hk/policies-and-procedures/pps-pics/
- group: operate
  title: ''
  type: Support
  url: https://ito.hkbu.edu.hk/contact-us.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/HKBUNLP
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/hong-kong-baptist-university/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hkbaptistu
- group: design
  href: https://artifacts.apis.io/hong-kong-baptist-university/conformance/hong-kong-baptist-university-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hong-kong-baptist-university-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hong-kong-baptist-university/authentication/hong-kong-baptist-university-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hong-kong-baptist-university-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hong-kong-baptist-university/security/hong-kong-baptist-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hong-kong-baptist-university-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hong-kong-baptist-university/plans/hong-kong-baptist-university-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hong-kong-baptist-university-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hong-kong-baptist-university/rate-limits/hong-kong-baptist-university-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hong-kong-baptist-university-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hong-kong-baptist-university/finops/hong-kong-baptist-university-finops.yml
  title: ''
  type: FinOps
  url: finops/hong-kong-baptist-university-finops.yml
- group: other
  href: https://artifacts.apis.io/hong-kong-baptist-university/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/hong-kong-baptist-university/terms/hong-kong-baptist-university-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hong-kong-baptist-university-terms-of-service.yml
coverage:
  detail: 'HKBU operates four surfaces of its own and publishes a machine-readable contract for none of them. The Shibboleth/SAML 2.0 IdP metadata at buidp01.hkbu.edu.hk is fully anonymous and complete, but it is federation metadata, not an HTTP API, so it yields no OpenAPI. The GenAI Platform API and the Moodle LTI 1.3 / web-services endpoints are both live and both answer 401/400 for credentials rather than 404, proving the surfaces exist while withholding their shape; neither publishes an OpenAPI or public developer documentation. The mobile-app backend is first-party only. The one place HKBU did publish an OpenAPI — scholars.hkbu.edu.hk/ws/api — is an Elsevier Pure tenancy (scholars.hkbu.edu.hk CNAMEs to hkbu.elsevierpure.com) whose contract belongs to Elsevier and has been removed from this repository along with everything derived from it — 115 files. Two secondary institution hosts could not be read: digital.lib.hkbu.edu.hk returns a 403 "Access Denied" page to every client tried including
    a full browser User-Agent, and scholars.hkbu.edu.hk/en/ sits behind a Cloudflare interstitial. State is gated rather than none because real surfaces were confirmed live behind credentials, and rather than vendor_only because the institution-operated set is genuine.'
  evidence:
  - note: SAML 2.0 metadata, application/xml, 12,306 bytes, scope hkbu.edu.hk.
    status: 200
    url: https://buidp01.hkbu.edu.hk/idp/shibboleth
  - note: 'POST without credentials: {"message":"API key is missing or invalid."}'
    status: 401
    url: https://genai.hkbu.edu.hk/general/rest/deployments/gpt-4o-mini/chat/completions?api-version=2024-05-01-preview
  - note: POST with an api-key header returns a distinct key-validation 401.
    status: 401
    url: https://genai.hkbu.edu.hk/general/rest/deployments/gpt-4o-mini/embeddings?api-version=2024-05-01-preview
  - note: Live IMS LTI 1.3 JWKS, one RSA RS256 key.
    status: 200
    url: https://buelearning.hkbu.edu.hk/mod/lti/certs.php
  - note: OAuth2 client-credentials token endpoint, invalid_request when called bare.
    status: 400
    url: https://buelearning.hkbu.edu.hk/mod/lti/token.php
  - note: Moodle Web Services enabled; returns invalidtoken, not a 404.
    status: 200
    url: https://buelearning.hkbu.edu.hk/webservice/rest/server.php?wsfunction=core_webservice_get_site_info&moodlewsrestformat=json
  - note: Elsevier Pure contract, key-gated. Tenant surface, not HKBU's contract.
    status: 401
    url: https://scholars.hkbu.edu.hk/ws/api/524/openapi.yaml
  - note: Pure OAI-PMH endpoint present but access-restricted.
    status: 401
    url: https://scholars.hkbu.edu.hk/ws/oai?verb=Identify
  - note: Mobile backend host live; no developer documentation.
    status: 200
    url: https://mapp-api.hkbu.edu.hk/html/app_privacy_policy.html
  - note: Library digital collections return an Access Denied page to every client tried.
    status: 403
    url: https://digital.lib.hkbu.edu.hk/
  - note: OIRP Data Hub; a link surface over Power BI reports, no data API.
    status: 200
    url: https://data-hub.hkbu.edu.hk/
  - note: Empty organisation, zero public repositories; not an institutional code presence.
    status: 200
    url: https://github.com/hkbu
  reason: auth-required
  state: gated
created: '2026-06-03'
description: 'Hong Kong Baptist University (HKBU) is a publicly funded, UGC-supported research university in Hong Kong SAR. Re-profiled on 2026-08-30 under the API Evangelist university pipeline, which settles WHO OPERATES each surface before crediting any contract. HKBU operates no central developer portal, no public API catalogue and no institution-wide GitHub organisation; github.com/hkbu exists but is empty, and the only active HKBU orgs are research labs (HKBUNLP, HKBU-HPML). What HKBU does operate itself, verified by live probe, is four things: a Shibboleth/SAML 2.0 identity provider at buidp01.hkbu.edu.hk registered in eduGAIN through the Hong Kong Access Federation since 2018 and serving 12KB of signed SAML metadata anonymously; a self-built GenAI Platform whose Azure-OpenAI-shaped chat-completions and embeddings endpoints answer on genai.hkbu.edu.hk behind an api-key header, undocumented publicly; a self-hosted Moodle at buelearning.hkbu.edu.hk publishing a live IMS LTI 1.3 JWKS
  and OAuth2 token endpoint under HKBU''s own signing keys; and a first-party mobile-app backend at mapp-api.hkbu.edu.hk with no public documentation. Everything that looks like an HKBU research API is not. The HKBU Scholars portal at scholars.hkbu.edu.hk is a CNAME to hkbu.elsevierpure.com — an Elsevier Pure tenancy. The 33 OpenAPI documents previously held in this repository were Elsevier''s Pure Web Service contract 5.35.0 (info.contact pure-support@elsevier.com), the same document other Pure institutions ship, and have been removed along with everything derived from them. The data is HKBU''s; the contract is Elsevier''s, and it scores in Elsevier''s repository, not here.'
finops:
- has_sources: true
  method: generated
  name: Hong Kong Baptist University Finops
  primary_unit: ''
  service_category: Education
  slug: hong-kong-baptist-university-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hong-kong-baptist-university.png
layout: provider
modified: '2026-08-30'
name: Hong Kong Baptist University
nav: Providers
network: true
overview: 'Hong Kong Baptist University is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Hong Kong, and UGC-Funded.


  Hong Kong Baptist University''s developer surface includes engineering blog, support, GitHub presence, authentication, and 17 more developer resources.'
plans:
- name: Hong Kong Baptist University Plans Pricing
  plan_count: 2
  slug: hong-kong-baptist-university-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Hong Kong Baptist University Rate Limits
  slug: hong-kong-baptist-university-rate-limits
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 18.4
      score: 24.3
      weight: 0.15
    base: 21.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.53
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 5.2
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 22.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hong-kong-baptist-university/hong-kong-baptist-university-2026-06-20T182824.png
security:
- kind: authentication
  name: Hong Kong Baptist University Authentication
  slug: hong-kong-baptist-university-authentication
  summary_line: apiKey/oauth2/saml/token · 5 schemes
- kind: domain-security
  name: Hong Kong Baptist University Domain Security
  slug: hong-kong-baptist-university-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hong-kong-baptist-university
tags:
- University
- Higher Education
- Education
- Hong Kong
- UGC-Funded
- Identity Federation
- Shibboleth
- SAML
- eduGAIN
- LMS
- LTI
- Artificial Intelligence
- Research Information
- Elsevier Pure
website: https://www.hkbu.edu.hk/
---
