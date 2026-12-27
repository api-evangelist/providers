---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Have I Been Pwned Agentic Access
  operation_count: 31
  slug: have-i-been-pwned-agentic-access
  summary_line: 31 operations · 6 acting
api_count: 4
apis:
- description: REST API for searching breached accounts, pastes, breach metadata, domain breach data, and stealer log entries. Authentication requires an hibp-api-key header (32-character key) along with a descripti
  name: Have I Been Pwned API v3
  slug: api-v3
- description: Free, unauthenticated, k-anonymity-based API to check whether a password hash appears in the 800+ million record Pwned Passwords dataset. Clients submit the first five characters of a SHA-1 hash and r
  name: Pwned Passwords API
  slug: pwned-passwords
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Breaches API from Have I Been Pwned — 1 operation(s) for breaches.
  name: Have I Been Pwned Breaches API
  phrasing_intents:
  - id: listBreaches
    intent: List all data breaches
    question: What data breaches have been recorded?
  - id: getBreachByName
    intent: Get a single data breach
    question: What happened in a particular data breach?
  - id: getLatestBreach
    intent: Get the newest data breach
    question: Which breach was added most recently?
  phrasing_ops: 3
  slug: have-i-been-pwned-breaches-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: The Subscription API from Have I Been Pwned — 1 operation(s) for subscription.
  name: Have I Been Pwned Subscription API
  phrasing_intents:
  - id: getSubscriptionStatus
    intent: Check my current subscription status and plan limits
    question: Which plan is my API key on, Core, Pro or High RPM?
  phrasing_ops: 1
  slug: have-i-been-pwned-subscription-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: Lookup breaches affecting an email address.
  name: Have I Been Pwned Breached Accounts API
  phrasing_intents:
  - id: getBreachesForAccount
    intent: Check an email for data breaches
    question: Has my email address been in a data breach?
  - id: getBreachesByRange
    intent: Check an email against breaches by hash prefix
    question: Can I check an email for breaches without sending the full address?
  phrasing_ops: 2
  slug: have-i-been-pwned-breached-accounts-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  conformant_ops: 0
  description: Enumerate classes of data exposed across breaches.
  name: Have I Been Pwned Data Classes API
  phrasing_intents:
  - id: listDataClasses
    intent: List data classes exposed in breaches
    question: Which data classes, like email or password, have been exposed in breaches?
  phrasing_ops: 1
  slug: have-i-been-pwned-data-classes-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: Verify and search domains you control.
  name: Have I Been Pwned Domain Search API
  phrasing_intents:
  - id: getBreachedDomain
    intent: List email addresses from breaches for a domain
    question: Which email addresses on my domain have been exposed in data breaches?
  - id: listSubscribedDomains
    intent: List domains my subscription monitors
    question: Which domains is my Have I Been Pwned subscription currently monitoring?
  - id: generateDnsToken
    intent: Generate a DNS TXT token for domain verification
    question: How do I prove I own a domain before monitoring it for breaches?
  - id: verifyDnsToken
    intent: Verify a DNS TXT record for domain ownership
    question: How do I confirm a DNS TXT record I added for a domain?
  - id: sendDomainVerificationEmail
    intent: Send a domain verification email
    question: Can I get a verification email sent to an alias on my domain?
  phrasing_ops: 5
  slug: have-i-been-pwned-domain-search-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: Lookup pastes referencing an email address.
  name: Have I Been Pwned Pastes API
  phrasing_intents:
  - id: getAccountPastes
    intent: Find pastes that reference an email
    question: Has my email address appeared in any pastes?
  phrasing_ops: 1
  slug: have-i-been-pwned-pastes-api
- baseURL: https://api.pwnedpasswords.com
  baseurl_source: contract
  description: K-anonymity range search for password hashes.
  name: Have I Been Pwned Range Search API
  phrasing_intents:
  - id: searchPasswordRange
    intent: Check whether a password hash prefix appears in breaches
    question: Has the password whose hash starts with ABC12 been pwned?
  phrasing_ops: 1
  slug: have-i-been-pwned-range-search-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: Search infostealer malware corpora by email or domain.
  name: Have I Been Pwned Stealer Logs API
  phrasing_intents:
  - id: getStealerLogsByEmail
    intent: Find websites that exposed an email
    question: Which websites have my email address been exposed on?
  - id: getStealerLogsByWebsiteDomain
    intent: Find emails exposed on a website
    question: Which email addresses were stolen from a particular website?
  - id: getStealerLogsByEmailDomain
    intent: Find aliases for an email domain
    question: What aliases exist for my email domain?
  phrasing_ops: 3
  slug: have-i-been-pwned-stealer-logs-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: Search an account directly or use an email hash prefix. Start with a known test account before integrating real addresses.
  name: Have I Been Pwned Account breaches API
  slug: have-i-been-pwned-account-breaches-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: Public breach metadata and data classes. No API key is required.
  name: Have I Been Pwned Breach catalogue API
  slug: have-i-been-pwned-breach-catalogue-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: Search and list domains verified for your subscription, or remove a domain from your account.
  name: Have I Been Pwned Domain searches API
  slug: have-i-been-pwned-domain-searches-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: Verify domain ownership with a DNS TXT record, a home page meta tag or an approval email before searching.
  name: Have I Been Pwned Domain verification API
  slug: have-i-been-pwned-domain-verification-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: Check password exposure using a hash prefix. Never send the password or its complete hash.
  name: Have I Been Pwned Pwned Passwords API
  slug: have-i-been-pwned-pwned-passwords-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: Inspect the capabilities and limits of your current subscription.
  name: Have I Been Pwned Subscription status API
  slug: have-i-been-pwned-subscription-status-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Breach API from Have I Been Pwned, for breach.
  name: Have I Been Pwned Breach API
  phrasing_intents:
  - id: getBreachByName
    intent: Look up a data breach
    question: Which data breach exposed my email address?
  phrasing_ops: 1
  slug: have-i-been-pwned-breach-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: The Breachedaccount API from Have I Been Pwned, for breachedaccount.
  name: Have I Been Pwned Breachedaccount API
  phrasing_intents:
  - id: getBreachedaccountByAccount
    intent: Check whether an account was in a breach
    question: Has my email address been in any data breaches?
  - id: getBreachedaccountRangeByPrefix
    intent: Search breached accounts by hash prefix
    question: How do I check an email address against breached accounts without sending it?
  phrasing_ops: 2
  slug: have-i-been-pwned-breachedaccount-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: The Breacheddomain API from Have I Been Pwned, for breacheddomain.
  name: Have I Been Pwned Breacheddomain API
  phrasing_intents:
  - id: getBreacheddomainByDomain
    intent: List breached email addresses for a domain
    question: Which email addresses on my domain have been exposed in data breaches?
  phrasing_ops: 1
  slug: have-i-been-pwned-breacheddomain-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: The Domainverification API from Have I Been Pwned, for domainverification.
  name: Have I Been Pwned Domainverification API
  phrasing_intents:
  - id: postDomainverificationGeneratednstoken
    intent: Generate a DNS TXT token for domain verification
    question: How do I get the TXT record value to prove I own a domain?
  - id: postDomainverificationVerifydnstoken
    intent: Verify a domain's DNS TXT token
    question: How do I confirm a domain is mine by checking its TXT record?
  - id: postDomainverificationSendemail
    intent: Send a domain verification email
    question: Can I send a verification email to an admin alias on my domain?
  phrasing_ops: 3
  slug: have-i-been-pwned-domainverification-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Latestbreach API from Have I Been Pwned, for latestbreach.
  name: Have I Been Pwned Latestbreach API
  phrasing_intents:
  - id: getLatestbreach
    intent: Get the most recently added data breach
    question: What is the most recent data breach added to Have I Been Pwned?
  phrasing_ops: 1
  slug: have-i-been-pwned-latestbreach-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: The Pasteaccount API from Have I Been Pwned, for pasteaccount.
  name: Have I Been Pwned Pasteaccount API
  phrasing_intents:
  - id: getPasteaccountByAccount
    intent: Find pastes of an email address
    question: Has my email address been posted in a paste?
  phrasing_ops: 1
  slug: have-i-been-pwned-pasteaccount-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: The Range API from Have I Been Pwned, for range.
  name: Have I Been Pwned Range API
  phrasing_intents:
  - id: getRangeByPrefix
    intent: Search pwned password suffixes by prefix
    question: How do I check whether a password hash has been pwned using k-anonymity?
  phrasing_ops: 1
  slug: have-i-been-pwned-range-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: The Stealerlogsbyemail API from Have I Been Pwned, for stealerlogsbyemail.
  name: Have I Been Pwned Stealerlogsbyemail API
  phrasing_intents:
  - id: getStealerlogsbyemailByEmail
    intent: Find info-stealer log domains for an email
    question: Which stolen credential log domains contain a given email address?
  phrasing_ops: 1
  slug: have-i-been-pwned-stealerlogsbyemail-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: The Stealerlogsbyemaildomain API from Have I Been Pwned, for stealerlogsbyemaildomain.
  name: Have I Been Pwned Stealerlogsbyemaildomain API
  phrasing_intents:
  - id: getStealerlogsbyemaildomainByDomain
    intent: Find email aliases stolen from a domain
    question: Which websites have credentials stolen from my company's email domain?
  phrasing_ops: 1
  slug: have-i-been-pwned-stealerlogsbyemaildomain-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: The Stealerlogsbywebsitedomain API from Have I Been Pwned, for stealerlogsbywebsitedomain.
  name: Have I Been Pwned Stealerlogsbywebsitedomain API
  phrasing_intents:
  - id: getStealerlogsbywebsitedomainByDomain
    intent: List stolen emails for a website domain
    question: Which websites have stolen credentials from a particular domain?
  phrasing_ops: 1
  slug: have-i-been-pwned-stealerlogsbywebsitedomain-api
- baseURL: https://haveibeenpwned.com/api/v3
  baseurl_source: declared
  description: The Subscribeddomains API from Have I Been Pwned, for subscribeddomains.
  name: Have I Been Pwned Subscribeddomains API
  phrasing_intents:
  - id: getSubscribeddomains
    intent: List domains on my subscription
    question: Which domains are on my Have I Been Pwned subscription?
  phrasing_ops: 1
  slug: have-i-been-pwned-subscribeddomains-api
artifact_total: 134
collections:
- collection_type: postman
  name: Have I Been Pwned API v3 Breached Accounts API
  slug: postman-have-i-been-pwned-breached-accounts-api
- collection_type: postman
  name: Have I Been Pwned API v3 Breached Accounts Breaches API
  slug: postman-have-i-been-pwned-breaches-api
- collection_type: postman
  name: Have I Been Pwned API v3 Breached Accounts Data Classes API
  slug: postman-have-i-been-pwned-data-classes-api
- collection_type: postman
  name: Have I Been Pwned API v3 Breached Accounts Domain Search API
  slug: postman-have-i-been-pwned-domain-search-api
- collection_type: postman
  name: Have I Been Pwned API v3 Breached Accounts Pastes API
  slug: postman-have-i-been-pwned-pastes-api
- collection_type: postman
  name: Have I Been Pwned API v3 Breached Accounts Range Search API
  slug: postman-have-i-been-pwned-range-search-api
- collection_type: postman
  name: Have I Been Pwned API v3 Breached Accounts Stealer Logs API
  slug: postman-have-i-been-pwned-stealer-logs-api
- collection_type: postman
  name: Have I Been Pwned API v3 Breached Accounts Subscription API
  slug: postman-have-i-been-pwned-subscription-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach API
  slug: open-have-i-been-pwned-breach-api
- collection_type: open
  name: Have I Been Pwned API v3 Breached Accounts API
  slug: open-have-i-been-pwned-breached-accounts-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Breachedaccount API
  slug: open-have-i-been-pwned-breachedaccount-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Breacheddomain API
  slug: open-have-i-been-pwned-breacheddomain-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Breaches API
  slug: open-have-i-been-pwned-breaches-api
- collection_type: open
  name: Have I Been Pwned API v3 Breached Accounts Data Classes API
  slug: open-have-i-been-pwned-data-classes-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Dataclasses API
  slug: open-have-i-been-pwned-dataclasses-api
- collection_type: open
  name: Have I Been Pwned API v3 Breached Accounts Domain Search API
  slug: open-have-i-been-pwned-domain-search-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Domainverification API
  slug: open-have-i-been-pwned-domainverification-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Latestbreach API
  slug: open-have-i-been-pwned-latestbreach-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Pasteaccount API
  slug: open-have-i-been-pwned-pasteaccount-api
- collection_type: open
  name: Have I Been Pwned API v3 Breached Accounts Pastes API
  slug: open-have-i-been-pwned-pastes-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Range API
  slug: open-have-i-been-pwned-range-api
- collection_type: open
  name: Have I Been Pwned API v3 Breached Accounts Range Search API
  slug: open-have-i-been-pwned-range-search-api
- collection_type: open
  name: Have I Been Pwned API v3 Breached Accounts Stealer Logs API
  slug: open-have-i-been-pwned-stealer-logs-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Stealerlogsbyemail API
  slug: open-have-i-been-pwned-stealerlogsbyemail-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Stealerlogsbyemaildomain API
  slug: open-have-i-been-pwned-stealerlogsbyemaildomain-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Stealerlogsbywebsitedomain API
  slug: open-have-i-been-pwned-stealerlogsbywebsitedomain-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Subscribeddomains API
  slug: open-have-i-been-pwned-subscribeddomains-api
- collection_type: open
  name: Have I Been Pwned API v3 Breach Subscription API
  slug: open-have-i-been-pwned-subscription-api
- collection_type: open
  name: Have I Been Pwned API v3
  slug: open-have-i-been-pwned
- collection_type: open
  name: Have I Been Pwned API v3
  slug: open-hibp
- collection_type: open
  name: Pwned Passwords API
  slug: open-pwned-passwords
common:
- group: build
  href: https://artifacts.apis.io/have-i-been-pwned/mcp/have-i-been-pwned-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/have-i-been-pwned-tool-crosswalk.yml
- group: operate
  title: ''
  type: Support
  url: https://support.haveibeenpwned.com/hc/en-au
- group: design
  href: https://artifacts.apis.io/have-i-been-pwned/rules/hibp-rules.yml
  title: ''
  type: Spectral
  url: rules/hibp-rules.yml
- group: design
  href: https://artifacts.apis.io/have-i-been-pwned/rules/have-i-been-pwned-rules.yml
  title: ''
  type: Spectral
  url: rules/have-i-been-pwned-rules.yml
- group: design
  href: https://artifacts.apis.io/have-i-been-pwned/rules/have-i-been-pwned-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/have-i-been-pwned-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/have-i-been-pwned/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/have-i-been-pwned/data-model/have-i-been-pwned-data-model.yml
  title: ''
  type: DataModel
  url: data-model/have-i-been-pwned-data-model.yml
- group: build
  href: https://artifacts.apis.io/have-i-been-pwned/cli/have-i-been-pwned-cli.yml
  title: ''
  type: CLI
  url: cli/have-i-been-pwned-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://www.troyhunt.com/beg-bounties/
- group: design
  href: https://artifacts.apis.io/have-i-been-pwned/errors/have-i-been-pwned-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/have-i-been-pwned-problem-types.yml
- group: design
  href: https://artifacts.apis.io/have-i-been-pwned/conformance/have-i-been-pwned-conformance.yml
  title: ''
  type: Conformance
  url: conformance/have-i-been-pwned-conformance.yml
- group: other
  href: https://artifacts.apis.io/have-i-been-pwned/overlays/have-i-been-pwned-breach-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/have-i-been-pwned-breach-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/have-i-been-pwned/mcp/have-i-been-pwned-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/have-i-been-pwned-mcp.yml
- group: auth
  href: https://artifacts.apis.io/have-i-been-pwned/well-known/have-i-been-pwned-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/have-i-been-pwned-www-security.txt
- group: auth
  href: https://artifacts.apis.io/have-i-been-pwned/well-known/have-i-been-pwned-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/have-i-been-pwned-security.txt
- group: agent
  href: https://artifacts.apis.io/have-i-been-pwned/well-known/have-i-been-pwned-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/have-i-been-pwned-well-known.yml
- group: other
  href: https://artifacts.apis.io/have-i-been-pwned/hosts/have-i-been-pwned-hosts.yml
  title: ''
  type: Hosts
  url: hosts/have-i-been-pwned-hosts.yml
- group: build
  href: https://artifacts.apis.io/have-i-been-pwned/integrations/have-i-been-pwned-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/have-i-been-pwned-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/have-i-been-pwned/vendors/have-i-been-pwned-vendors.yml
  title: ''
  type: Vendors
  url: vendors/have-i-been-pwned-vendors.yml
- group: build
  href: https://artifacts.apis.io/have-i-been-pwned/packages/have-i-been-pwned-packages.yml
  title: ''
  type: SDKs
  url: packages/have-i-been-pwned-packages.yml
- group: build
  href: https://artifacts.apis.io/have-i-been-pwned/packages/have-i-been-pwned-packages.yml
  title: ''
  type: Packages
  url: packages/have-i-been-pwned-packages.yml
- group: start
  title: ''
  type: Login
  url: https://haveibeenpwned.com/Dashboard/SignIn
- group: commercial
  href: https://artifacts.apis.io/have-i-been-pwned/finops/have-i-been-pwned-finops.yml
  title: ''
  type: FinOps
  url: finops/have-i-been-pwned-finops.yml
- group: other
  href: https://artifacts.apis.io/have-i-been-pwned/capabilities/have-i-been-pwned-capability-edges.yml
  title: Have I Been Pwned Business Capability Map
  type: CapabilityMap
  url: capabilities/have-i-been-pwned-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/have-i-been-pwned/agentic-access/have-i-been-pwned-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/have-i-been-pwned-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/have-i-been-pwned/security/have-i-been-pwned-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/have-i-been-pwned-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/have-i-been-pwned/security/have-i-been-pwned-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/have-i-been-pwned-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/have-i-been-pwned/authentication/have-i-been-pwned-authentication.yml
  title: ''
  type: Authentication
  url: authentication/have-i-been-pwned-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HaveIBeenPwned
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/haveibeenpwned
- group: company
  title: ''
  type: Website
  url: https://haveibeenpwned.com
- group: docs
  title: ''
  type: Documentation
  url: https://haveibeenpwned.com/API/v3
- group: commercial
  title: ''
  type: Pricing
  url: https://haveibeenpwned.com/API/Key
- group: start
  title: ''
  type: Signup
  url: https://haveibeenpwned.com/API/Key
- group: operate
  title: ''
  type: FAQ
  url: https://haveibeenpwned.com/FAQs
- group: company
  title: ''
  type: Blog
  url: https://www.troyhunt.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/haveibeenpwned
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/haveibeenpwned/overview
- group: start
  title: ''
  type: Portal
  url: https://haveibeenpwned.com
- group: commercial
  href: https://artifacts.apis.io/have-i-been-pwned/plans/have-i-been-pwned-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/have-i-been-pwned-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/have-i-been-pwned/rate-limits/have-i-been-pwned-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/have-i-been-pwned-rate-limits.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://haveibeenpwned.com/API/v3#License
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haveibeenpwned.com/Privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.haveibeenpwned.com
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/have-i-been-pwned/rules/hibp-rules.yml
  title: ''
  type: SpectralRules
  url: rules/hibp-rules.yml
- group: design
  href: https://artifacts.apis.io/have-i-been-pwned/json-ld/have-i-been-pwned-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/have-i-been-pwned-context.jsonld
- group: design
  href: https://artifacts.apis.io/have-i-been-pwned/vocabulary/have-i-been-pwned-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/have-i-been-pwned-vocabulary.yml
- group: build
  title: Email Address Extractor (CLI)
  type: Tools
  url: https://github.com/HaveIBeenPwned/EmailAddressExtractor
- group: other
  title: ''
  type: Branding
  url: https://github.com/HaveIBeenPwned/Branding
- group: commercial
  href: https://artifacts.apis.io/have-i-been-pwned/terms/have-i-been-pwned-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/have-i-been-pwned-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/have-i-been-pwned/privacy/have-i-been-pwned-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/have-i-been-pwned-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/have-i-been-pwned/eligibility/have-i-been-pwned-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/have-i-been-pwned-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/have-i-been-pwned/data-license/have-i-been-pwned-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/have-i-been-pwned-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://haveibeenpwned.com/.well-known/agent-skills/index.json
created: '2026-05-11'
description: Have I Been Pwned (HIBP) is a free service operated by Troy Hunt that lets individuals and organizations check whether their email addresses, phone numbers, passwords, or domains have appeared in known data breaches, pastes, or stealer logs. The service aggregates billions of compromised records and exposes both free and paid endpoints, including the k-anonymity Pwned Passwords API. The v3 REST API at haveibeenpwned.com requires an hibp-api-key header for breach, paste, domain, and stealer log endpoints and is offered across Core, Pro, and High RPM subscription tiers.
examples:
- key_count: 3
  name: Hibp Generate Dns Token Example
  slug: hibp-generate-dns-token-example
- key_count: 3
  name: Hibp Get Breach By Name Example
  slug: hibp-get-breach-by-name-example
- key_count: 3
  name: Hibp Get Breached Domain Example
  slug: hibp-get-breached-domain-example
- key_count: 3
  name: Hibp Get Breaches By Range Example
  slug: hibp-get-breaches-by-range-example
- key_count: 3
  name: Hibp Get Breaches For Account Example
  slug: hibp-get-breaches-for-account-example
- key_count: 3
  name: Hibp Get Latest Breach Example
  slug: hibp-get-latest-breach-example
- key_count: 3
  name: Hibp Get Pastes For Account Example
  slug: hibp-get-pastes-for-account-example
- key_count: 3
  name: Hibp Get Stealer Logs By Email Domain Example
  slug: hibp-get-stealer-logs-by-email-domain-example
- key_count: 3
  name: Hibp Get Stealer Logs By Email Example
  slug: hibp-get-stealer-logs-by-email-example
- key_count: 3
  name: Hibp Get Stealer Logs By Website Domain Example
  slug: hibp-get-stealer-logs-by-website-domain-example
- key_count: 3
  name: Hibp Get Subscription Status Example
  slug: hibp-get-subscription-status-example
- key_count: 3
  name: Hibp List Breaches Example
  slug: hibp-list-breaches-example
- key_count: 3
  name: Hibp List Data Classes Example
  slug: hibp-list-data-classes-example
- key_count: 3
  name: Hibp List Subscribed Domains Example
  slug: hibp-list-subscribed-domains-example
- key_count: 4
  name: Pwned Passwords Search Range Example
  slug: pwned-passwords-search-range-example
features:
- description: Lookup all breaches containing an email address.
  name: Email Breach Search
- description: Privacy-preserving breach lookup by SHA-1 prefix.
  name: K-Anonymity Email Search
- description: Discover paste-site dumps referencing an email.
  name: Paste Search
- description: Surface infostealer captures by email, website domain, or email domain.
  name: Stealer Log Lookup
- description: Subscribe to monitor owned domains via DNS or email verification.
  name: Domain Monitoring
- description: Inspect monitored domains and pending renewals.
  name: Subscribed Domains Inventory
- description: K-anonymity password compromise lookups with optional response padding.
  name: Pwned Passwords (Free)
- description: Inspect the calling key's tier, RPM, and feature flags.
  name: Subscription Tier Introspection
finops:
- has_sources: false
  method: generated
  name: Have I Been Pwned Finops
  primary_unit: ''
  service_category: ''
  slug: have-i-been-pwned-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/have-i-been-pwned.png
integrations:
- description: 1Password leverages Pwned Passwords to flag compromised credentials.
  name: 1Password Watchtower
- description: Firefox's breach-notification feature is powered by HIBP.
  name: Mozilla Firefox Monitor
- description: Identity providers use Pwned Passwords to enforce password policies.
  name: Okta / Auth0
- description: Cloudflare hosts and accelerates the Pwned Passwords k-anonymity API.
  name: Cloudflare
- description: Banned-password lists can incorporate Pwned Passwords data.
  name: Microsoft Entra (Azure AD)
json_schemas:
- name: Breach_2
  property_count: 19
  slug: have-i-been-pwned-breach-2
- name: BreachName
  property_count: 1
  slug: have-i-been-pwned-breach-name
- name: Breach
  property_count: 19
  slug: have-i-been-pwned-breach
- name: BreachedAccountRangeEntry
  property_count: 2
  slug: have-i-been-pwned-breached-account-range-entry
- name: BreachedAccountRangeResult
  property_count: 2
  slug: have-i-been-pwned-breached-account-range-result
- name: DomainEmailVerificationRequest
  property_count: 2
  slug: have-i-been-pwned-domain-email-verification-request
- name: DomainVerificationDnsTokenResponse
  property_count: 1
  slug: have-i-been-pwned-domain-verification-dns-token-response
- name: DomainVerificationEmailRequest
  property_count: 2
  slug: have-i-been-pwned-domain-verification-email-request
- name: DomainVerificationMetaTagResponse
  property_count: 1
  slug: have-i-been-pwned-domain-verification-meta-tag-response
- name: DomainVerificationRequest
  property_count: 1
  slug: have-i-been-pwned-domain-verification-request
- name: Paste
  property_count: 5
  slug: have-i-been-pwned-paste
- name: SubscribedDomain
  property_count: 5
  slug: have-i-been-pwned-subscribed-domain
- name: SubscriptionStatus
  property_count: 11
  slug: have-i-been-pwned-subscription-status
- name: TruncatedBreach
  property_count: 1
  slug: have-i-been-pwned-truncated-breach
- name: Breach
  property_count: 19
  slug: hibp-breach
- name: BreachedAccountRangeEntry
  property_count: 2
  slug: hibp-breached-account-range-entry
- name: Paste
  property_count: 5
  slug: hibp-paste
- name: SubscribedDomain
  property_count: 5
  slug: hibp-subscribed-domain
- name: SubscriptionStatus
  property_count: 11
  slug: hibp-subscription-status
- name: PwnedPasswordsRangeResult
  property_count: 2
  slug: pwned-passwords-range-result
json_structures:
- name: Hibp Breach Structure
  property_count: 0
  slug: hibp-breach-structure
- name: Hibp Paste Structure
  property_count: 0
  slug: hibp-paste-structure
- name: Hibp Subscription Status Structure
  property_count: 0
  slug: hibp-subscription-status-structure
jsonld:
- class_count: 12
  name: Have I Been Pwned Context
  property_count: 22
  slug: have-i-been-pwned-context
layout: provider
mcp_servers:
- description: Remote MCP server at haveibeenpwned.com.
  name: Have I Been Pwned MCP Server
  slug: have-i-been-pwned-mcp-yml
modified: '2026-08-08'
name: Have I Been Pwned
nav: Providers
network: true
overview: 'Have I Been Pwned publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Breaches API, Subscription API, Breached Accounts API, and 24 more. Tagged areas include Security, Data Breaches, Pwned Passwords, Identity, and Threat Intelligence.


  The Have I Been Pwned catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Have I Been Pwned''s developer surface includes support, CLI, authentication, documentation, pricing, signup flow, FAQ, and 48 more developer resources.'
plans:
- name: Have I Been Pwned Plans Pricing
  plan_count: 6
  slug: have-i-been-pwned-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Have I Been Pwned Rate Limits
  slug: have-i-been-pwned-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Have I Been Pwned — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: have-i-been-pwned-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Have I Been Pwned API Rules
  rule_count: 69
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 13
  slug: have-i-been-pwned-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Have I Been Pwned — hibp rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 7
  slug: hibp-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.79
  coverage:
    artifact_dirs: 44
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 45.5
    contract_quality: 77.1
    developer_ergonomics: 51.7
    discoverability: 83.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/have-i-been-pwned/have-i-been-pwned-2026-06-20T182538.png
security:
- kind: authentication
  name: Have I Been Pwned Authentication
  slug: have-i-been-pwned-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Have I Been Pwned Domain Security
  slug: have-i-been-pwned-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Have I Been Pwned Vulnerability Disclosure
  slug: have-i-been-pwned-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: have-i-been-pwned-domain-verification-dns
  slug: have-i-been-pwned-domain-verification-dns
  url: https://artifacts.apis.io/have-i-been-pwned/skills/have-i-been-pwned-domain-verification-dns.md
- name: have-i-been-pwned-domainverification
  slug: have-i-been-pwned-domainverification
  url: https://artifacts.apis.io/have-i-been-pwned/skills/have-i-been-pwned-domainverification.md
slug: have-i-been-pwned
solutions:
- description: Entry tier ($3.95/mo) for hobbyists and small projects.
  name: Pwned 1
- description: Mid-volume tier with stealer-log access.
  name: Pwned 2
- description: High-volume tier for security vendors and MSSPs.
  name: Pwned 3
- description: Enterprise tier with auto subdomain verification.
  name: Pwned 4
- description: Top tier ($995/mo) for large identity-protection platforms.
  name: Pwned 5
- description: Always-free k-anonymity password lookup at api.pwnedpasswords.com.
  name: Pwned Passwords (Free)
tags:
- Security
- Data Breaches
- Pwned Passwords
- Identity
- Threat Intelligence
- Credential Stuffing
use_cases:
- description: Block sign-ups using credentials known to be in public breaches.
  name: Account Takeover Prevention
- description: Quickly enumerate breaches and pastes touching an affected user.
  name: Incident Response Triage
- description: Continuously detect when a domain's users appear in new breaches.
  name: Domain Risk Monitoring
- description: Reject candidate passwords already present in the Pwned Passwords corpus.
  name: Password Strength Enforcement
- description: Detect infostealer-captured credentials before adversaries weaponize them.
  name: Stealer Log Notification
website: https://haveibeenpwned.com
---
